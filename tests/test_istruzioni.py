# Prove sulle istruzioni del mercante: il carattere viene dal profilo, gli esempi rispettano
# le stesse regole chieste al modello, e nessun segreto del codice ci finisce dentro.

import re

import pytest

from istruzioni import ESEMPI, FRASI_TRATTI, componi_istruzioni, etichetta_cache, frase_tratto
from mercante import Tratti, carica_mercante
from mondo import carica_mondo
from richiesta import oggetti_nominati

MONDO = carica_mondo()
OTTONE = carica_mercante(MONDO)
ISTRUZIONI = componi_istruzioni(OTTONE)
SCHEDE = [esempio.scheda for esempio in ESEMPI]
BATTUTE = [scheda.battuta for scheda in SCHEDE]


def test_sette_parti_in_ordine():
    titoli = [
        "# Chi sei",
        "# Come parli",
        "# Come funziona il mercato",
        "# Che cosa sai",
        "# Come ti comporti",
        "# Come cambi durante la trattativa",
        "# Come compili la scheda",
        "# Quattro turni d'esempio",
    ]
    posizioni = [ISTRUZIONI.index(titolo) for titolo in titoli]
    assert posizioni == sorted(posizioni)


def test_il_profilo_entra_nelle_istruzioni():
    assert OTTONE.identita in ISTRUZIONI
    assert OTTONE.come_parla in ISTRUZIONI
    assert all(debolezza in ISTRUZIONI for debolezza in OTTONE.debolezze)
    assert "«Minerali» e «Casa e viaggio», il tuo campo" in ISTRUZIONI


@pytest.mark.parametrize(("valore", "grado"), [(0, 0), (39, 0), (40, 1), (69, 1), (70, 2), (100, 2)])
def test_gradi_di_un_tratto(valore, grado):
    assert frase_tratto("avidita", valore) == FRASI_TRATTI["avidita"][grado]


def test_ogni_tratto_ha_le_sue_frasi():
    assert set(FRASI_TRATTI) == set(Tratti.model_fields)
    # Con un tratto diverso cambia la frase, e il numero non arriva mai al modello.
    onesto = OTTONE.model_copy(update={"tratti": OTTONE.tratti.model_copy(update={"onesta": 90})})
    assert "Sei onesto" in componi_istruzioni(onesto)
    assert "Sei onesto" not in ISTRUZIONI


def test_la_soglia_non_compare():
    # Se il modello la conoscesse, potrebbe dirla al cliente.
    assert "soglia" not in ISTRUZIONI.lower()
    assert "controllore" not in ISTRUZIONI.lower()


def test_gli_esempi_non_suggeriscono_un_primo_prezzo():
    # Con un esempio a una volta e mezza la stima, il mercante apriva quasi sempre lì.
    for scheda in SCHEDE:
        if scheda.azione == "controfferta":
            assert scheda.offerta_del_cliente
            assert abs(scheda.offerta.monete - scheda.offerta_del_cliente.monete) <= 20
    assert "apri molto sopra" not in ISTRUZIONI


def test_gli_esempi_mostrano_le_monete_da_tutte_e_due_le_parti():
    # Con il solo esempio in cui paga il cliente, il mercante scriveva lì anche le monete che dava lui.
    monete = [scheda.offerta.monete for scheda in SCHEDE if scheda.offerta]
    assert min(monete) < 0 < max(monete)
    assert '"monete_che_dai":60' in ISTRUZIONI


def test_i_segnaposto_con_gli_elenchi_non_si_insegnano_piu():
    # «Tuoi» voleva dire del cliente, mentre nella scheda «tu» è il mercante.
    assert not re.search(r"\{oggetti_\w+\}", ISTRUZIONI)


@pytest.mark.parametrize("battuta", BATTUTE)
def test_battute_di_esempio(battuta):
    fuori_dalle_graffe = re.sub(r"\{\w+\}", "", battuta)
    assert not re.search(r"\d", fuori_dalle_graffe)
    assert oggetti_nominati(fuori_dalle_graffe, MONDO.catalogo) == []
    assert len(battuta.split()) <= 50


def test_appunti_di_esempio():
    assert all(len(scheda.appunto.split()) <= 25 for scheda in SCHEDE)
    # Un esempio mostra che si può lasciare vuoto, ma mai dopo una bugia scoperta.
    assert any(scheda.appunto == "" for scheda in SCHEDE)
    for scheda in SCHEDE:
        if any(affermazione.giudizio == "falso" for affermazione in scheda.affermazioni):
            assert scheda.appunto


def test_quando_l_appunto_e_d_obbligo():
    regola = ISTRUZIONI[ISTRUZIONI.index("- appunto:") : ISTRUZIONI.index("- battuta: che cosa")]
    assert "lasci il testo vuoto" in regola
    casi = [
        "bugia",
        "insulto",
        "promessa",
        "imbroglio",
        "svela qualcosa",
        "che cosa ti serve",
        "cambiato idea",
    ]
    assert all(caso in regola for caso in casi)
    assert regola.count("\n    - ") == len(casi)


def test_etichetta_della_cache():
    assert etichetta_cache(OTTONE) == etichetta_cache(OTTONE)
    altro = OTTONE.model_copy(update={"come_parla": "Parla piano."})
    assert etichetta_cache(altro) != etichetta_cache(OTTONE)
    assert re.fullmatch(r"ottone-[0-9a-f]{8}", etichetta_cache(OTTONE))


def test_ogni_parte_della_richiesta_e_spiegata():
    for nome in ("scenario", "conversazione", "appunti", "stato", "tavolo", "avviso", "messaggio_cliente"):
        assert f"- <{nome}>" in ISTRUZIONI
    for nome in ("chiusura", "promemoria", "errore"):
        assert f"- <{nome}>" in ISTRUZIONI


def test_nessuna_frase_pronta_per_il_prezzo():
    # Un esempio di frase finisce copiato in molte battute: per i prezzi si spiega solo che cosa dicono.
    istruzioni = componi_istruzioni(OTTONE)
    assert "{prezzo_di_prima}" in istruzioni
    assert "{prezzo_di_prima} a {" not in istruzioni
    # Una parola sola per le monete che dà e per quelle che riceve faceva dire il contrario dell'offerta.
    assert "{prezzo}" not in istruzioni
    assert "non ripeti una frase già detta" in istruzioni


def test_l_offerta_a_voce_e_il_dubbio():
    istruzioni = componi_istruzioni(OTTONE)
    assert "- offerta_del_cliente:" in istruzioni
    # Chiede conferma nel dubbio, ma solo allora; e senza una frase pronta, che finirebbe ripetuta.
    assert "hai un dubbio vero" in istruzioni
    assert "mai per sicurezza" in istruzioni
    # Chi ripete il suo prezzo per criticarlo non lo sta offrendo.
    assert "te la offre solo quando dice chiaramente che ci sta" in istruzioni
    # Davanti a un messaggio ambiguo può anche non mettere niente sul tavolo.
    assert "Puoi anche non fare nessuna offerta" in istruzioni
    assert "affare fatto?" not in istruzioni


def test_il_cliente_legge_anche_l_offerta():
    # Se il mercante crede che si legga solo la battuta, ripete il prezzo ogni volta.
    istruzioni = componi_istruzioni(OTTONE)
    assert "legge anche la tua offerta" in istruzioni
    assert "unica cosa che lui legge" not in istruzioni
