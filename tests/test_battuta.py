# Prove sulla battuta: che cosa il codice corregge da solo, che cosa lascia al modello e come la legge
# il cliente, con articoli e preposizioni giusti per ogni oggetto del catalogo.

import pytest

from battuta import (
    ancora_valida,
    con_articolo,
    detta_dal_cliente,
    in_vista,
    riempi,
    sistema,
    valori_segnaposto,
)
from mondo import carica_mondo
from offerta import Offerta
from richiesta import nome_cercabile
from scheda import ValoreDichiarato
from somme import NUMERI

CATALOGO = carica_mondo().catalogo
TIPI = {tipo.id: tipo for tipo in CATALOGO}
VENDITA = Offerta(oggetti_mercante=["tenda"], oggetti_cliente=[], monete=320)
SCAMBIO = Offerta(oggetti_mercante=["tenda"], oggetti_cliente=["sella"], monete=50)


def corretta(testo, mia=VENDITA, sua=None, dichiarati=(), prima=None, ammessi=None):
    """La battuta corretta, com'è prima di riempire le graffe."""
    offerte = [offerta for offerta in (mia, sua) if offerta]
    return sistema(
        testo,
        valori_segnaposto(mia, sua, list(dichiarati), CATALOGO, prima),
        CATALOGO,
        somme={abs(o.monete) for o in offerte},
        chiesti=sua.oggetti_mercante if sua else [],
        ammessi=ammessi,
    )


def letta(testo, mia=VENDITA, sua=None, dichiarati=(), prima=None):
    """La battuta come arriva al cliente."""
    valori = valori_segnaposto(mia, sua, list(dichiarati), CATALOGO, prima)
    return riempi(corretta(testo, mia, sua, dichiarati, prima).testo, valori)


def tipi_di_correzione(sistemata):
    return [correzione.tipo for correzione in sistemata.correzioni]


@pytest.mark.parametrize(
    ("scritta", "attesa"),
    [
        ("{tenda} è tua a {prezzo}.", "La tenda è tua a 320 monete."),
        ("Per {oggetti_miei} voglio {prezzo}.", "Per la tenda voglio 320 monete."),
        ("Torniamo a {tenda}. {prezzo}, e basta.", "Torniamo alla tenda. 320 monete, e basta."),
        ("Il pregio di {tenda}... {tenda} è unica.", "Il pregio della tenda... la tenda è unica."),
        ("Che dici di {anello_argento}?", "Che dici dell'anello d'argento?"),
        ("Guarda {frecce} e {arco_corto_tasso}!", "Guarda le frecce e l'arco corto di tasso!"),
        ("Quella {tenda} vale.", "Quella tenda vale."),
    ],
)
def test_battuta_letta_dal_cliente(scritta, attesa):
    assert letta(scritta) == attesa


def test_offerta_del_cliente_e_valore_dichiarato():
    sua = Offerta(oggetti_mercante=["tenda"], oggetti_cliente=["sella"], monete=1)
    dichiarati = [ValoreDichiarato(oggetto="tenda", monete=600)]
    testo = "{oggetti_cliente} e {prezzo_cliente}? {tenda} vale {valore_tenda}."
    assert letta(testo, sua=sua, dichiarati=dichiarati) == "La sella e 1 moneta? La tenda vale 600 monete."


def test_ogni_oggetto_con_articolo_e_preposizioni():
    for tipo in CATALOGO:
        nome = nome_cercabile(tipo)
        # Niente confezioni e niente virgolette: «gli ami», non «gli ami (scatola)».
        assert "(" not in nome
        assert "«" not in nome
        assert con_articolo(tipo).endswith(nome)
        # Una vocale vuole l'apostrofo, tranne con «gli» e «le».
        if nome[0] in "aeiou" and tipo.articolo not in ("gli", "le"):
            assert con_articolo(tipo, "di") == f"dell'{nome}"
        assert " ".join(con_articolo(tipo, "a").split()) == con_articolo(tipo, "a")
    assert con_articolo(TIPI["zafferano"], "di") == "dello zafferano"
    assert con_articolo(TIPI["ami"], "a") == "agli ami"
    assert con_articolo(TIPI["esche"], "su") == "sulle esche"
    assert con_articolo(TIPI["pugnale"], "in") == "nel pugnale"


@pytest.mark.parametrize(
    "scritta",
    ["La tenda è tua a {prezzo}.", "Il pregio della tenda è la tela.", "Per la tenda voglio {prezzo}."],
)
def test_nome_a_mano_corretto_senza_cambiare_la_frase(scritta):
    sistemata = corretta(scritta)
    assert tipi_di_correzione(sistemata) == ["nome a mano"]
    assert "{tenda}" in sistemata.testo
    assert letta(scritta) == scritta.replace("{prezzo}", "320 monete")


def test_nome_a_mano_senza_articolo_determinativo_resta_com_e():
    # «una {tenda}» diventerebbe «una la tenda»: si conta e basta.
    sistemata = corretta("Con {prezzo} ti porti via una tenda.")
    assert tipi_di_correzione(sistemata) == ["nome a mano"]
    assert sistemata.testo == "Con {prezzo} ti porti via una tenda."


def test_oggetto_nominato_per_modo_di_dire():
    # Sotto la battuta il cliente legge l'offerta vera: nominare altro non lo inganna.
    sistemata = corretta("Vuoi la tenda per il prezzo di una lanterna.")
    assert tipi_di_correzione(sistemata) == ["nome a mano", "nome a mano"]
    assert sistemata.estranei == []
    assert letta("La spilla di smalto non ce l'ho.") == "La spilla di smalto non ce l'ho."


def test_oggetti_ammessi():
    assert corretta("La spada corta no.", ammessi={"tenda"}).estranei == ["spada_corta"]
    assert corretta("La tenda no.", ammessi={"tenda"}).estranei == []


@pytest.mark.parametrize(
    "testo", ["Una notte in sella stanca.", "Il prezzo sale, se aspetti.", "Se ami la caccia, guarda."]
)
def test_parole_comuni_che_sembrano_oggetti(testo):
    sistemata = corretta(testo)
    assert sistemata.testo == testo
    assert sistemata.correzioni == []
    assert sistemata.estranei == []


@pytest.mark.parametrize(
    ("scritta", "attesa", "tipo"),
    [
        ("{prezzo} monete.", "320 monete.", "monete ripetuto"),
        ("{drago_rosso} non ce l'ho.", "drago rosso non ce l'ho.", "nome inventato"),
        ("Prendi la {tenda}.", "Prendi la tenda.", "articolo ripetuto"),
        ("Torniamo alla {tenda}.", "Torniamo alla tenda.", "articolo ripetuto"),
        ("Ci sto col {tenda}.", "Ci sto con la tenda.", "articolo ripetuto"),
        ("Mi dai {oggetti_cliente}.", "Mi dai la sella.", "graffe scambiate"),
    ],
)
def test_graffe_corrette_dal_codice(scritta, attesa, tipo):
    mia = SCAMBIO if tipo == "graffe scambiate" else VENDITA
    assert letta(scritta, mia=mia) == attesa
    assert tipi_di_correzione(corretta(scritta, mia=mia)) == [tipo]


def test_nome_per_esteso_tra_graffe():
    assert letta("{la spilla di smalto} è bella.") == "La spilla di smalto è bella."


@pytest.mark.parametrize(
    ("monete", "piena", "vuota"),
    [(320, "monete_che_ricevi", "monete_che_dai"), (-320, "monete_che_dai", "monete_che_ricevi")],
)
def test_le_monete_hanno_il_nome_della_loro_direzione(monete, piena, vuota):
    valori = valori_segnaposto(VENDITA.model_copy(update={"monete": monete}), None, [], CATALOGO)
    assert valori[piena] == 320
    # Il modello che scambia le parti usa una somma che non c'è, e la battuta torna indietro.
    assert vuota not in valori
    sistemata = sistema(f"Allora {{{vuota}}}.", valori, CATALOGO, set())
    assert sistemata.senza_valore == [f"{{{vuota}}}"]


def test_da_una_somma_all_altra_con_i_nomi_della_scheda():
    prima = VENDITA.model_copy(update={"monete": 400})
    valori = valori_segnaposto(VENDITA, None, [], CATALOGO, prima=prima)
    sistemata = sistema("Da {monete_che_ricevi} scendo a {monete_che_ricevi}.", valori, CATALOGO, set())
    assert riempi(sistemata.testo, valori) == "Da 400 scendo a 320 monete."


@pytest.mark.parametrize("segnaposto", ["{prezzo_cliente}", "{oggetti_tuoi}", "{valore_tenda}"])
def test_segnaposto_senza_un_valore(segnaposto):
    # Il cliente non ha offerto niente, e in una vendita non ci sono oggetti suoi.
    assert corretta(f"Con {segnaposto} non ci compri niente.").senza_valore == [segnaposto]


def test_uno_scambio_alla_pari_non_ha_un_prezzo():
    alla_pari = SCAMBIO.model_copy(update={"monete": 0})
    assert corretta("Voglio {prezzo}.", mia=alla_pari).senza_valore == ["{prezzo}"]


@pytest.mark.parametrize(
    ("scritta", "contata", "diverse"),
    [
        ("Te la lascio a 320 monete.", True, []),
        ("Te la lascio a trecentoventi monete.", True, []),
        ("Te la lascio a trecento monete.", True, ["trecento monete"]),
        ("Te la lascio a 1.200.", True, ["1.200"]),
        ("Per trecento, ed è un regalo.", True, ["trecento"]),
        ("Dammi tre monete.", True, ["tre monete"]),
        ("Vendo qui da trent'anni.", False, []),
        ("Ne ho viste per quaranta inverni.", False, []),
        ("Facciamo due passi, col vento che tira.", False, []),
        ("Non vale una moneta.", False, []),
    ],
)
def test_somme_scritte_a_mano(scritta, contata, diverse):
    sistemata = corretta(scritta)
    assert ("prezzo a mano" in tipi_di_correzione(sistemata)) == contata
    assert sistemata.somme_diverse == diverse


def test_la_somma_giusta_in_cifre_torna_tra_graffe():
    assert corretta("Te la lascio a 320 monete.").testo == "Te la lascio a {monete_che_ricevi}."


def test_numeri_in_lettere():
    attesi = {
        "due": 2,
        "ventuno": 21,
        "ventotto": 28,
        "trentatre": 33,
        "cento": 100,
        "centodieci": 110,
        "trecentoventi": 320,
        "mille": 1000,
        "milleduecento": 1200,
        "duemilacinquecentoquarantasette": 2547,
    }
    assert {parola: NUMERI[parola] for parola in attesi} == attesi
    assert "vento" not in NUMERI


@pytest.mark.parametrize(
    ("offerta", "attesa"),
    [
        (VENDITA, "la tenda per 320 monete"),
        (SCAMBIO, "la tenda in cambio della sella e di 50 monete"),
        (
            Offerta(oggetti_mercante=["tenda"], oggetti_cliente=["ambra"], monete=0),
            "la tenda in cambio dell'ambra",
        ),
        (
            Offerta(oggetti_mercante=[], oggetti_cliente=["sella"], monete=-700),
            "700 monete in cambio della sella",
        ),
        (
            Offerta(oggetti_mercante=["tenda", "corda", "ami"], oggetti_cliente=[], monete=1),
            "la tenda, la corda e gli ami per 1 moneta",
        ),
        (
            Offerta(oggetti_mercante=["tenda"], oggetti_cliente=[], monete=-50),
            "la tenda e 50 monete in cambio di niente",
        ),
    ],
)
def test_offerta_scritta_dal_codice(offerta, attesa):
    assert in_vista(offerta, CATALOGO) == attesa


@pytest.mark.parametrize(
    ("offerta", "attesa"),
    [
        (VENDITA, "Vorrei la tenda per 320 monete."),
        (
            Offerta(oggetti_mercante=[], oggetti_cliente=["sella"], monete=-700),
            "Vorrei 700 monete in cambio della sella.",
        ),
        (
            Offerta(oggetti_mercante=[], oggetti_cliente=["sella"], monete=50),
            "Ti do la sella e 50 monete, senza niente in cambio.",
        ),
    ],
)
def test_il_messaggio_di_chi_compila_e_non_scrive(offerta, attesa):
    assert detta_dal_cliente(offerta, CATALOGO) == attesa


OFFERTA_DEL_CLIENTE = Offerta(oggetti_mercante=["tenda"], oggetti_cliente=[], monete=95)


@pytest.mark.parametrize(
    ("scritta", "attesa"),
    [
        # Frasi scritte davvero dal modello: chiama «oggetti del cliente» ciò che il cliente vuole comprare.
        ("Con {prezzo_cliente} vuoi {oggetti_cliente}?", "Con 95 monete vuoi la tenda?"),
        ("Mi metti {prezzo_cliente} per {oggetti_miei}.", "Mi metti 95 monete per la tenda."),
        ("Tu, che con {oggetti_cliente} vorresti la tenda!", "Tu, che con 95 monete vorresti la tenda!"),
    ],
)
def test_oggetto_che_il_cliente_vuole_comprare(scritta, attesa):
    assert letta(scritta, mia=None, sua=OFFERTA_DEL_CLIENTE) == attesa
    assert "graffe scambiate" in tipi_di_correzione(corretta(scritta, None, OFFERTA_DEL_CLIENTE))


def test_articolo_dentro_le_graffe():
    assert letta("Tieniti {lo zaffiro_grezzo}.") == "Tieniti lo zaffiro grezzo."


@pytest.mark.parametrize(
    "scritta",
    [
        "Da {prezzo} scendo a {prezzo}.",
        "Da {prezzo} sono sceso a {prezzo}.",
        "Da {prezzo_di_prima} scendo a {prezzo}.",
        # Con i segnaposto invertiti il cliente leggerebbe «da 320 scendo a 400».
        "Da {prezzo} scendo a {prezzo_di_prima}.",
    ],
)
def test_il_prezzo_di_prima(scritta):
    prima = VENDITA.model_copy(update={"monete": 400})
    # Comunque li scriva, si parte dal prezzo di prima e si arriva a quello di adesso.
    attesa = scritta.replace("{prezzo_di_prima}", "{prezzo}").replace("{prezzo}", "400", 1)
    assert letta(scritta, prima=prima) == attesa.replace("{prezzo}", "320 monete")


def test_il_prezzo_di_prima_da_solo():
    prima = VENDITA.model_copy(update={"monete": 400})
    scritta = "Prima volevo {prezzo_di_prima}. Adesso mi bastano {prezzo}."
    assert letta(scritta, prima=prima) == "Prima volevo 400 monete. Adesso mi bastano 320 monete."


def test_senza_un_offerta_precedente_non_c_e_un_prezzo_di_prima():
    assert corretta("Da {prezzo_di_prima} scendo.").senza_valore == ["{prezzo_di_prima}"]


@pytest.mark.parametrize(
    ("offerta", "attesa"),
    [
        (VENDITA, "resta la tenda per 320 monete"),
        (SCAMBIO, "resta la tenda in cambio della sella e di 50 monete"),
        (
            Offerta(oggetti_mercante=["frecce"], oggetti_cliente=[], monete=90),
            "restano le frecce per 90 monete",
        ),
        (
            Offerta(oggetti_mercante=["tenda", "corda"], oggetti_cliente=[], monete=400),
            "restano la tenda e la corda per 400 monete",
        ),
        (
            Offerta(oggetti_mercante=[], oggetti_cliente=["sella"], monete=-700),
            "restano 700 monete in cambio della sella",
        ),
    ],
)
def test_offerta_ancora_valida(offerta, attesa):
    assert ancora_valida(offerta, CATALOGO) == attesa


@pytest.mark.parametrize(
    ("scritta", "attesa"),
    [
        ("Voglio {prezzo} in monete.", "Voglio 320 monete."),
        ("Voglio {prezzo} di monete sopra.", "Voglio 320 monete sopra."),
        ("Voglio {prezzo} in monete sonanti.", "Voglio 320 monete sonanti."),
        ("Voglio {prezzo} in mano.", "Voglio 320 monete in mano."),
    ],
)
def test_monete_dette_due_volte(scritta, attesa):
    assert letta(scritta) == attesa


@pytest.mark.parametrize(
    ("scritta", "attesa"),
    [
        ("Da {prezzo_di_prima} a {preizzo} scendo.", "Da 400 a 320 monete scendo."),
        ("Da {prezzo_di_preregoristrata} a {prezzo}.", "Da 400 a 320 monete."),
        ("Da {prezzo_di_primo} scendo.", "Da 400 monete scendo."),
        # Il nome del campo nella scheda al posto di quello nella battuta.
        ("{oggetti_mercante} per {prezzo}.", letta("{oggetti_miei} per {prezzo}.")),
        # Un oggetto che non esiste resta com'era scritto: non somiglia a nessun prezzo.
        ("Ti do anche {corda_nuova}.", "Ti do anche corda nuova."),
    ],
)
def test_un_segnaposto_storpiato(scritta, attesa):
    prima = VENDITA.model_copy(update={"monete": 400})
    assert letta(scritta, prima=prima) == attesa


def test_un_segnaposto_storpiato_senza_valore():
    # Non c'è un prezzo di prima: si dice al modello, invece di mostrare al cliente parole senza senso.
    assert corretta("Da {prezzo_di_primo} scendo.").senza_valore == ["{prezzo_di_prima}"]
