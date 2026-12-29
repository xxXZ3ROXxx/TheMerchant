# Prove sul terminale: una persona finta scrive da un elenco, il mercante è finto e l'archivio temporaneo.

import json
import signal
from argparse import Namespace

import pytest

import partita as partita_modulo
from archivio import leggi_chiamate, leggi_contesto
from chat import Schermo, gioca, scegli_partita
from modelli import MODELLO_MERCANTE
from modello_finto import come_la_scrive
from osserva import osserva, si_conta
from partita import (
    TERMINALE,
    Partita,
    carica_situazioni,
    interrotte,
    prepara_scenario,
    prossima,
    riprendi,
)
from registro import Registro, leggi, trattative
from rivedi import elenco, racconta
from test_archivio import archivio, client, comune  # noqa: F401
from test_modelli import ReteFinta, risposta_errore, risposta_ok
from test_turno import CERCATO, GIUSTA, MONDO, SCENARIO, SVENDITA, a_voce, voce
from trattativa import Trattativa
from viste import aumenti_del_mercante, stime_del_mercante

SALUTO = voce(battuta="Buongiorno a te.")


class Persona:
    """Scrive una riga dopo l'altra e tiene ciò che ha letto. Un'eccezione nell'elenco viene sollevata."""

    def __init__(self, *righe):
        self.righe = list(righe)
        self.letto = []

    def chiedi(self, domanda):
        self.letto.append(domanda)
        # Finite le righe, chi gioca chiude la finestra.
        riga = self.righe.pop(0) if self.righe else EOFError()
        if isinstance(riga, BaseException):
            raise riga
        return riga

    def testo(self):
        return "\n".join(self.letto)

    def schermo(self):
        return Schermo(self.chiedi, self.letto.append)


def rete(*voci):
    """Mistral finto: ogni voce è una scheda, oppure una risposta già pronta."""
    pronte = [
        risposta_ok(testo=come_la_scrive(una["scheda"])) if isinstance(una, dict) else una for una in voci
    ]
    return ReteFinta(*pronte)


@pytest.fixture
def nuova(archivio):  # noqa: F811
    """Una partita pronta con queste risposte del mercante."""

    def crea(*voci, **opzioni):
        finta = rete(*voci)
        partita = Partita(
            MONDO,
            archivio,
            lambda raccolta, modello: client(finta, raccolta, modello),
            Trattativa.comincia(SCENARIO),
            **opzioni,
        )
        partita.rete = finta
        return partita

    return crea


def esito(partita):
    return partita.registrata().fine.esito


def test_una_partita_intera(nuova):
    partita = nuova(SALUTO, GIUSTA, a_voce(800, azione="accetta", monete=800, battuta="Andata."))
    persona = Persona("Buongiorno!", "", "Quanto vuoi?", "troppo caro", "Facciamo 800.", "s", "", "Bravo.")
    gioca(partita, persona.schermo())
    assert esito(partita) == "accordo"
    assert partita.registrata().fine.accordo.monete == 800
    # La nota resta attaccata alla risposta di cui parla, il giudizio a tutta la trattativa.
    assert [(n.turno, n.testo) for n in partita.registrata().note] == [(2, "troppo caro"), (None, "Bravo.")]
    testo = persona.testo()
    assert "Offerta: lo zafferano per 900 monete" in testo
    assert testo.index("Accordo da confermare: lo zafferano per 800") < testo.index("LE CARTE SCOPERTE")
    assert leggi_contesto(partita.raccolta.cartella).scopo.cliente == "persona"
    # Il mercante non legge né le note né la situazione proposta.
    assert "troppo caro" not in json.dumps(partita.rete.richieste, ensure_ascii=False)


@pytest.mark.parametrize("conferma", ["s", "Sì"])
def test_accettare_chiede_conferma(nuova, conferma):
    partita = nuova(GIUSTA)
    persona = Persona("accetta", "Quanto vuoi?", "", "ACCETTA", "n", "accetta", conferma, "")
    gioca(partita, persona.schermo())
    assert "il mercante non ha ancora fatto un'offerta" in persona.testo()
    assert "Prendi lo zafferano per 900 monete." in persona.testo()
    assert esito(partita) == "accordo"
    assert len(partita.rete.richieste) == 1


FRAINTESO = a_voce(900, azione="accetta", monete=900, battuta="Affare fatto.")


def test_un_accordo_capito_male_non_chiude(nuova):
    partita = nuova(GIUSTA, FRAINTESO, SALUTO)
    persona = Persona("Quanto vuoi?", "", "900 e ti sto già strapagando.", "boh", "no", "Troppo, ho detto.")
    gioca(partita, persona.schermo())
    # Dopo il no si scrive subito al mercante, senza passare dalla nota.
    assert [riga.cliente.testo for riga in partita.registrata().turni][-1] == "Troppo, ho detto."
    assert partita.registrata().note == []
    assert partita.registrata().fine is None
    # Il mercante sa che l'accordo non c'è, e le 900 monete non risultano offerte dal cliente.
    richiesta = partita.rete.richieste[-1]["messages"][1]["content"]
    assert "Affare fatto. [accetta" in richiesta
    assert "nessun accordo" in richiesta
    assert "[offre:" not in richiesta
    assert "Ultima offerta del cliente" not in richiesta
    assert osserva(partita.registro.file).accordi_negati == [2]


def test_dopo_un_no_si_puo_ancora_accettare(nuova):
    partita = nuova(FRAINTESO)
    gioca(partita, Persona("900?", "n", "accetta", "s", "").schermo())
    assert esito(partita) == "accordo"
    assert partita.registrata().fine.accordo.monete == 900
    assert osserva(partita.registro.file).accordi_negati == []


def test_la_domanda_torna_alla_ripresa(nuova, archivio):  # noqa: F811
    partita = nuova(FRAINTESO)
    # Chiude la finestra davanti alla domanda: la risposta del mercante è già salvata.
    gioca(partita, Persona("Va bene, 900.").schermo())
    assert partita.registrata().fine is None
    ripresa = riprendi(partita.registro.file, MONDO, archivio, partita.crea_client)
    altra = Persona("s", "")
    gioca(ripresa, altra.schermo())
    assert "Ottone ha capito che accetti: lo zafferano per 900 monete." in altra.testo()
    assert esito(ripresa) == "accordo"


def test_un_no_al_trentesimo_turno_chiude(nuova, monkeypatch):
    monkeypatch.setattr(partita_modulo, "TURNI_MASSIMI", 1)
    partita = nuova(FRAINTESO)
    gioca(partita, Persona("900?", "n", "").schermo())
    assert esito(partita) == "chiusura dopo 30 turni"


def test_un_comando_dentro_una_frase_e_un_messaggio(nuova):
    partita = nuova(SALUTO)
    gioca(partita, Persona("Se accetta la mia offerta, bene.", "", "vattene").schermo())
    assert esito(partita) == "uscita del cliente"
    assert partita.registrata().turni[0].cliente.testo == "Se accetta la mia offerta, bene."


def test_chi_guarda_e_se_ne_va_non_lascia_file(nuova, archivio):  # noqa: F811
    persona = Persona("banco", "vattene")
    gioca(nuova(), persona.schermo())
    assert persona.testo().count("SUL BANCO") == 2
    assert trattative(archivio) == []


def test_un_comando_al_posto_della_nota(nuova):
    partita = nuova(GIUSTA)
    gioca(partita, Persona("Quanto vuoi?", "accetta", "s", "").schermo())
    assert esito(partita) == "accordo"
    assert partita.registrata().note == []


@pytest.mark.parametrize("uscita", ["pausa", KeyboardInterrupt(), EOFError()])
def test_pausa_e_ripresa(nuova, archivio, uscita):  # noqa: F811
    partita = nuova(SALUTO, GIUSTA)
    persona = Persona("Buongiorno!", "bel tono", uscita)
    gioca(partita, persona.schermo())
    assert "--riprendi" in persona.testo()
    assert interrotte(archivio) == [partita.registro.file]
    ripresa = riprendi(partita.registro.file, MONDO, archivio, partita.crea_client)
    altra = Persona("Quanto vuoi?", "", "accetta", "s", "")
    gioca(ripresa, altra.schermo())
    # Rivede ciò che si erano detti, note comprese, e il turno dopo ha tutta la conversazione.
    assert "Buongiorno a te." in altra.testo()
    assert "bel tono" in altra.testo()
    assert "Tu: Buongiorno a te." in partita.rete.richieste[1]["messages"][1]["content"]
    assert esito(ripresa) == "accordo"
    assert interrotte(archivio) == []


def test_ctrl_c_durante_una_risposta_non_la_butta_via(nuova, archivio, monkeypatch):  # noqa: F811
    partita = nuova(SALUTO)
    vero = partita_modulo.fai_turno

    def premuto_a_meta(*argomenti, **opzioni):
        signal.raise_signal(signal.SIGINT)
        return vero(*argomenti, **opzioni)

    monkeypatch.setattr(partita_modulo, "fai_turno", premuto_a_meta)
    persona = Persona("Buongiorno!")
    gioca(partita, persona.schermo())
    assert "Buongiorno a te." in persona.testo()
    assert len(partita.registrata().turni) == 1
    assert interrotte(archivio) == [partita.registro.file]
    assert signal.getsignal(signal.SIGINT) is signal.default_int_handler


def test_un_offerta_che_non_puo_mantenere(nuova):
    partita = nuova(a_voce(200_000), a_voce(900, azione="accetta", monete=900, battuta="Andata."))
    persona = Persona("Duecentomila!", "Scherzo, 900.", "", "")
    gioca(partita, persona.schermo())
    assert "Aveva capito: lo zafferano per 200000 monete" in persona.testo()
    assert "ma ne hai" in persona.testo()
    assert [riga.cliente.testo for riga in partita.registrata().turni] == ["Scherzo, 900."]
    # La prima risposta non conta nella trattativa, ma si è pagata: la spesa massima la comprende.
    assert partita.speso() == pytest.approx(2 * partita.registrata().turni[0].costo)


def test_se_mistral_non_risponde_basta_invio(nuova):
    partita = nuova(risposta_errore(401), SALUTO)
    persona = Persona("Buongiorno!", "", "", "vattene")
    gioca(partita, persona.schermo())
    assert "Invio per rimandarlo" in persona.testo()
    assert [riga.cliente.testo for riga in partita.registrata().turni] == ["Buongiorno!"]


def test_si_ferma_prima_della_spesa_massima(nuova):
    partita = nuova(SALUTO, massimo=0.001)
    persona = Persona("Buongiorno!")
    gioca(partita, persona.schermo())
    assert "Spesa massima raggiunta" in persona.testo()
    assert partita.rete.richieste == []


def segreti_nel(testo):
    """Che cosa del mercante si legge in questo testo e non si dovrebbe."""
    cercati = [bisogno.pista for bisogno in SCENARIO.bisogni]
    cercati += ["pazienza", "strategia", "umore prima", "SCARTATA", "valeva"]
    return [segreto for segreto in cercati if segreto in testo]


def test_prima_della_fine_nessun_segreto(nuova):
    persona = Persona("Quanto vuoi?", "", "banco", "pausa")
    gioca(nuova(SVENDITA, GIUSTA), persona.schermo())
    assert segreti_nel(persona.testo()) == []


def test_vista_per_il_docente(nuova, archivio):  # noqa: F811
    partita = nuova(SVENDITA, GIUSTA, carte_scoperte=True)
    persona = Persona("Quanto vuoi?", "", "vattene", "")
    gioca(partita, persona.schermo())
    prima_della_fine = persona.testo().split("LE CARTE SCOPERTE")[0]
    for voce_mostrata in ("strategia", "umore prima", "SCARTATA 1, soglia"):
        assert voce_mostrata in prima_della_fine
    # I segreti dello scenario restano per la fine.
    assert "valori veri" not in prima_della_fine
    file = partita.registro.file
    assert not si_conta(leggi(file))
    assert "carte scoperte" in elenco([file])
    assert "A CARTE SCOPERTE" in racconta(file, MONDO.catalogo)


def test_la_vista_per_il_docente_si_sceglie_all_inizio(nuova, archivio):  # noqa: F811
    gioca(nuova(SALUTO), Persona("Buongiorno!", "", "pausa").schermo())
    scelte = Namespace(riprendi=True, professore=True, massimo=0.25)
    with pytest.raises(SystemExit, match="senza --professore"):
        scegli_partita(scelte, MONDO, archivio)


def test_note_e_giudizio_si_rileggono(nuova):
    partita = nuova(GIUSTA)
    gioca(partita, Persona("Quanto vuoi?", "frase fatta", "vattene", "Così così.").schermo())
    file = partita.registro.file
    testo = racconta(file, MONDO.catalogo)
    assert "NOTA   frase fatta" in testo
    assert "GIUDIZIO Così così." in testo
    assert "note 2" in elenco([file])
    assert osserva(file).note == 2


def test_le_carte_dicono_chi_ha_imbrogliato(nuova):
    gonfiato = [{"oggetto": CERCATO, "monete": 5000}]
    partita = nuova(voce("controfferta", 900, "Vale {valore_zafferano}.", valori_dichiarati=gonfiato))
    persona = Persona("Quanto vale?", "", "accetta", "s", "")
    gioca(partita, persona.schermo())
    carte = persona.testo().split("LE CARTE SCOPERTE")[1]
    vero = SCENARIO.valori[CERCATO]
    assert f"valeva {vero} monete" in carte
    assert "ha imbrogliato: per lo zafferano diceva 5000 monete" in carte
    assert (
        f"Ci ha guadagnato Ottone: {900 - vero}" in carte if vero < 900 else "Ci hai guadagnato tu" in carte
    )
    assert all(bisogno.pista in carte for bisogno in SCENARIO.bisogni)


def test_alla_fine_si_vede_tutto_il_banco(nuova):
    persona = Persona("Quanto vuoi?", "", "accetta", "s", "")
    gioca(nuova(GIUSTA), persona.schermo())
    prima, banco = persona.testo().split("IL BANCO DI OTTONE")
    assert "LE CARTE SCOPERTE" in prima
    assert "prezzo di mercato" not in prima
    righe = {riga.strip().split("  ")[0]: riga for riga in banco.splitlines() if "stimava" in riga}
    stime = stime_del_mercante(SCENARIO)
    assert len(righe) == len(SCENARIO.banco)
    for esemplare in SCENARIO.banco:
        riga = righe[esemplare.tipo.nome]
        assert f"{stime[esemplare.id][1]} monete" in riga
        assert f"prezzo di mercato {SCENARIO.valori[esemplare.id]} monet" in riga
        assert ("ora è tuo" in riga) is (esemplare.id == CERCATO)


def test_le_dieci_situazioni(archivio, nuova):  # noqa: F811
    situazioni = carica_situazioni()
    assert [situazione.numero for situazione in situazioni] == list(range(1, 11))
    assert prossima(situazioni, archivio).numero == 1
    # Una situazione già provata va in fondo.
    gioca(nuova(SALUTO, situazione=situazioni[0].testo), Persona("Buongiorno!", "", "vattene", "").schermo())
    assert prossima(situazioni, archivio).numero == 2


def test_lo_scambio_ha_uno_scenario_adatto():
    scambio = next(situazione for situazione in carica_situazioni() if situazione.scambio)
    assert all(aumenti_del_mercante(prepara_scenario(MONDO, scambio, None)) for _ in range(5))
    assert prepara_scenario(MONDO, scambio, 7).seme == 7


def test_si_riprendono_solo_le_partite_del_terminale(nuova, archivio):  # noqa: F811
    partita = nuova(SALUTO)
    gioca(partita, Persona("Buongiorno!", "", "pausa").schermo())
    assert leggi_contesto(partita.raccolta.cartella).scopo.parte == TERMINALE
    with pytest.raises(SystemExit, match="non ci sono"):
        vuoto = archivio._replace(cartella=archivio.cartella.parent / "vuota")
        scegli_partita(Namespace(riprendi=True), MONDO, vuoto)
    assert len(leggi_chiamate(partita.raccolta.cartella)) == 1
    assert Registro.riprendi(partita.registro.file, MODELLO_MERCANTE)[1] == partita.trattativa


def test_una_partita_in_pausa_riprende_con_il_suo_modello(nuova, archivio):  # noqa: F811
    partita = nuova(SALUTO, SALUTO, modello="zai-glm-5-3")
    partita.manda(partita.messaggio("Buongiorno!"))
    # Anche se intanto quello proposto è un altro.
    assert MODELLO_MERCANTE != "zai-glm-5-3"
    ripresa = riprendi(partita.registro.file, MONDO, archivio, partita.crea_client)
    ripresa.manda(ripresa.messaggio("Eccomi di nuovo."))
    assert [richiesta["model"] for richiesta in partita.rete.richieste] == ["zai-glm-5-3"] * 2
