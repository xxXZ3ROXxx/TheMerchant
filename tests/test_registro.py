# Prove sul registro: da un file si rifà l'intera trattativa, ogni modo di finire lascia la sua riga e
# un'interruzione in qualsiasi punto non cambia il risultato. Il modello è finto, i file temporanei.

import json

import pytest

import registro as registro_modulo
from archivio import (
    LUCCHETTO,
    Raccolta,
    RaccoltaRipresa,
    leggi_chiamate,
    leggi_contesto,
    leggi_controlli,
    richiesta_intera,
    sincronizza,
)
from cliente_regole import MossaNonValida
from modelli import MODELLO_MERCANTE, ModelloNonDisponibile
from modello_finto import come_la_scrive
from offerta import Offerta
from registro import (
    Registro,
    RipresaImpossibile,
    TrattativaOccupata,
    leggi,
    occupa,
    ricostruisci,
    trattative,
)
from richiesta import componi
from stato import Statistiche
from test_archivio import SCOPO, archivio, client, comune  # noqa: F401
from test_modelli import ReteFinta, risposta_errore, risposta_ok
from test_turno import CERCATO, GIUSTA, MONDO, SCENARIO, SVENDITA, congedo, in_monete, modello, voce
from trattativa import TURNI_MASSIMI, MessaggioCliente, Trattativa
from turno import fai_turno, il_cliente_accetta, il_cliente_se_ne_va

SUO = SCENARIO.cliente.inventario[0].id
CAMBIA = [{"statistica": "pazienza", "variazione": -7, "motivo": "prova"}]
# Cinque turni diversi: chiacchiere, un'offerta, una scheda da rifare, un umore che cambia.
MESSAGGI = [
    MessaggioCliente(testo="Buongiorno, c'è lo zafferano?"),
    in_monete(200),
    in_monete(300),
    MessaggioCliente(testo="E tu che fai la sera?"),
    in_monete(350),
]
RISPOSTE = [
    [voce()],
    [voce("controfferta", 950, "{oggetti_miei} a {prezzo}.", variazioni_stato=CAMBIA)],
    [SVENDITA, GIUSTA],
    [voce(battuta="Conto le monete.")],
    [voce("rifiuta", battuta="Troppo poco.", variazioni_stato=CAMBIA)],
]


@pytest.fixture
def raccolta(archivio):  # noqa: F811
    return Raccolta(SCOPO, archivio)


@pytest.fixture
def aperta(raccolta):
    """Una trattativa appena cominciata con il suo registro."""
    trattativa = Trattativa.comincia(SCENARIO)
    return trattativa, Registro.comincia(raccolta, "prova", trattativa, MODELLO_MERCANTE, "copione")


def gioca(trattativa, registro, messaggio, risposte):
    finto = modello(*risposte)
    return fai_turno(trattativa, messaggio, MONDO.catalogo, finto, registro=registro), finto


def test_dal_file_si_rifa_tutta_la_trattativa(aperta):
    trattativa, registro = aperta
    turni = [
        gioca(trattativa, registro, messaggio, risposte)[0]
        for messaggio, risposte in zip(MESSAGGI, RISPOSTE, strict=True)
    ]
    registrata = leggi(registro.file)
    assert ricostruisci(registrata) == trattativa
    assert registrata.fine is None
    assert [riga.battuta for riga in registrata.turni] == [turno.battuta for turno in turni]
    assert [riga.offerta for riga in registrata.turni] == [turno.offerta for turno in turni]
    # Le statistiche si leggono turno per turno, e ogni turno comincia da dove è finito quello prima.
    assert registrata.turni[0].prima == SCENARIO.statistiche
    assert [riga.prima for riga in registrata.turni[1:]] == [riga.dopo for riga in registrata.turni[:-1]]
    assert registrata.turni[1].dopo.pazienza == registrata.turni[1].prima.pazienza - 7
    # La scheda scartata resta con la sua regola, e si è pagata.
    assert [[e.regola for e in c.errori] for c in registrata.turni[2].controlli] == [["soglia"], []]
    assert registrata.turni[2].costo == pytest.approx(turni[2].costo())


def test_dopo_un_interruzione_il_mercante_riceve_la_stessa_richiesta(aperta):
    trattativa, registro = aperta
    for messaggio, risposte in zip(MESSAGGI, RISPOSTE, strict=True):
        ripreso, com_era = Registro.riprendi(registro.file, MODELLO_MERCANTE)
        senza_fermarsi = componi(trattativa, messaggio, MONDO.catalogo)
        # Si continua a giocare solo dalla copia riletta: a ogni giro il programma è come ripartito.
        _, finto = gioca(com_era, ripreso, messaggio, risposte)
        assert finto.richieste[0] == senza_fermarsi
        gioca(trattativa, None, messaggio, risposte)
        assert com_era == trattativa
    assert [riga.numero for riga in leggi(registro.file).turni] == [1, 2, 3, 4, 5]


@pytest.mark.parametrize("taglio", [1, 40, 400])
def test_una_riga_scritta_a_meta_si_rigioca(aperta, taglio):
    trattativa, registro = aperta
    for messaggio, risposte in zip(MESSAGGI[:2], RISPOSTE[:2], strict=True):
        gioca(trattativa, registro, messaggio, risposte)
    intero = registro.file.read_bytes()
    registro.file.write_bytes(intero[:-taglio])
    ripreso, com_era = Registro.riprendi(registro.file, MODELLO_MERCANTE)
    assert len(com_era.scambi) == 1
    gioca(com_era, ripreso, MESSAGGI[1], RISPOSTE[1])
    assert com_era == trattativa
    # Tutte le righe del file sono di nuovo intere.
    assert len(leggi(registro.file).turni) == 2


def test_si_rilegge_anche_una_scheda_senza_l_offerta_del_cliente(aperta):
    # Le trattative più vecchie non hanno questo campo: valgono ancora.
    trattativa, registro = aperta
    gioca(trattativa, registro, MESSAGGI[1], RISPOSTE[1])
    testo = registro.file.read_text(encoding="utf-8")
    registro.file.write_text(testo.replace('"offerta_del_cliente":null,', ""), encoding="utf-8")
    assert "offerta_del_cliente" not in registro.file.read_text(encoding="utf-8")
    assert ricostruisci(leggi(registro.file)) == trattativa


def test_le_note_non_disturbano_la_trattativa(aperta):
    trattativa, registro = aperta
    gioca(trattativa, registro, MESSAGGI[0], RISPOSTE[0])
    registro.aggiungi_nota("Questa è forzata.", 1)
    il_cliente_se_ne_va(trattativa, registro)
    registro.aggiungi_nota("Bravo, ma avaro.")
    registrata = leggi(registro.file)
    assert [(nota.turno, nota.testo) for nota in registrata.note] == [
        (1, "Questa è forzata."),
        (None, "Bravo, ma avaro."),
    ]
    assert registrata.fine.esito == "uscita del cliente"
    assert ricostruisci(registrata) == trattativa


def test_un_taglio_dentro_una_lettera_accentata(aperta):
    trattativa, registro = aperta
    gioca(trattativa, registro, MESSAGGI[0], RISPOSTE[0])
    intero = registro.file.read_bytes()
    registro.file.write_bytes(intero[: intero.rfind("è".encode()) + 1])
    assert leggi(registro.file).turni == []


def esito_di(registro):
    return leggi(registro.file).fine.esito


def test_accordo_del_mercante(aperta):
    trattativa, registro = aperta
    gioca(trattativa, registro, in_monete(900), [voce("accetta", 900, "Affare fatto.")])
    fine = leggi(registro.file).fine
    valore = SCENARIO.valori[CERCATO]
    assert (fine.esito, fine.turni, fine.guadagno_vero) == ("accordo", 1, 900 - valore)
    basso, alto = fine.guadagno_creduto
    assert basso <= alto
    assert fine.accordo.monete == 900


def test_accordo_del_cliente(aperta):
    trattativa, registro = aperta
    gioca(trattativa, registro, MESSAGGI[0], [GIUSTA])
    prima = registro.file.read_text(encoding="utf-8")
    il_cliente_accetta(trattativa, MONDO.catalogo, registro, "Va bene, prendilo.")
    fine = leggi(registro.file).fine
    # Finisce subito: nessuna altra battuta, solo la riga finale.
    assert (fine.esito, fine.turni, fine.saluto) == ("accordo", 1, "Va bene, prendilo.")
    assert fine.accordo == trattativa.ultima_del_mercante()
    assert registro.file.read_text(encoding="utf-8").startswith(prima)
    with pytest.raises(ValueError, match="già chiusa"):
        il_cliente_se_ne_va(trattativa, registro)


def test_uno_scambio_con_un_oggetto_che_gli_serviva(aperta):
    trattativa, registro = aperta
    bisogni = {bisogno.oggetto.id for bisogno in SCENARIO.bisogni}
    serve = next(e.id for e in SCENARIO.cliente.inventario if e.id in bisogni)
    scambio = Offerta(oggetti_mercante=[CERCATO], oggetti_cliente=[serve], monete=0)
    accetta = voce("accetta", battuta="Affare fatto.", offerta=scambio.model_dump())
    # Il messaggio nomina l'oggetto, altrimenti il mercante non potrebbe chiederlo.
    gioca(trattativa, registro, MessaggioCliente(testo="Alla pari.", offerta=scambio), [accetta])
    fine = leggi(registro.file).fine
    assert fine.bisogni_soddisfatti == [serve]
    assert fine.guadagno_vero == SCENARIO.valori[serve] - SCENARIO.valori[CERCATO]


def test_uscita_del_cliente(aperta):
    trattativa, registro = aperta
    il_cliente_se_ne_va(trattativa, registro, "Troppo caro, addio.")
    fine = leggi(registro.file).fine
    assert (fine.esito, fine.accordo, fine.guadagno_vero) == ("uscita del cliente", None, None)


@pytest.mark.parametrize(
    ("statistica", "valore", "risposte", "esito"),
    [
        ("pazienza", 0, [voce("caccia", battuta="Fuori!")], "cliente cacciato"),
        ("fretta", 100, [voce("rimanda", battuta="Torna domani.")], "trattativa rimandata"),
        ("pazienza", 60, [SVENDITA] * 3 + [congedo("Buona strada.")], "rifiuto imposto"),
    ],
)
def test_il_mercante_chiude(aperta, statistica, valore, risposte, esito):
    trattativa, registro = aperta
    trattativa.statistiche = trattativa.statistiche.model_copy(update={statistica: valore})
    gioca(trattativa, registro, in_monete(100), risposte)
    assert esito_di(registro) == esito
    assert ricostruisci(leggi(registro.file)).esito == esito


def test_chiusura_dopo_trenta_turni(aperta):
    trattativa, registro = aperta
    for _ in range(TURNI_MASSIMI - 1):
        gioca(trattativa, registro, MESSAGGI[0], [voce()])
    gioca(trattativa, registro, MESSAGGI[0], [voce("rimanda", battuta="Si è fatto tardi.")])
    assert esito_di(registro) == "chiusura dopo 30 turni"
    assert leggi(registro.file).fine.turni == TURNI_MASSIMI


def test_un_offerta_impossibile_non_costa_e_non_cambia_niente(aperta):
    trattativa, registro = aperta
    prima = registro.file.read_bytes()
    finto = modello()
    offerta = Offerta(oggetti_mercante=[SUO], oggetti_cliente=[], monete=5)
    with pytest.raises(MossaNonValida):
        fai_turno(
            trattativa,
            MessaggioCliente(testo="Ecco", offerta=offerta),
            MONDO.catalogo,
            finto,
            registro=registro,
        )
    assert finto.richieste == []
    assert trattativa.scambi == []
    assert registro.file.read_bytes() == prima


def test_con_un_altro_mercante_non_si_riprende(aperta, monkeypatch):
    _, registro = aperta
    with pytest.raises(RipresaImpossibile, match="mercante è cambiato"):
        Registro.riprendi(registro.file, "mistral-5-flash")
    monkeypatch.setattr(registro_modulo, "etichetta_cache", lambda mercante, compilate: "ottone-nuovo")
    with pytest.raises(RipresaImpossibile, match="ottone-nuovo"):
        Registro.riprendi(registro.file, MODELLO_MERCANTE)


def test_un_altro_computer_non_riprende(aperta, monkeypatch):
    monkeypatch.setattr(registro_modulo.platform, "node", lambda: "altro")
    with pytest.raises(RipresaImpossibile, match="altro computer"):
        Registro.riprendi(aperta[1].file, MODELLO_MERCANTE)


def test_se_si_ferma_prima_dell_ultima_riga_la_fine_si_completa(aperta):
    trattativa, registro = aperta
    gioca(trattativa, registro, in_monete(900), [voce("accetta", 900, "Affare fatto.")])
    completo = registro.file.read_text(encoding="utf-8")
    righe = completo.splitlines(keepends=True)
    registro.file.write_text("".join(righe[:-1]), encoding="utf-8")
    with pytest.raises(RipresaImpossibile, match="già finita: accordo"):
        Registro.riprendi(registro.file, MODELLO_MERCANTE)
    fine, attesa = (
        json.loads(testo.splitlines()[-1]) for testo in (registro.file.read_text(encoding="utf-8"), completo)
    )
    assert {**fine, "quando": None} == {**attesa, "quando": None}


def test_una_trattativa_salvata_non_si_sovrascrive(raccolta, aperta):
    with pytest.raises(FileExistsError):
        Registro.comincia(raccolta, "prova", aperta[0], MODELLO_MERCANTE)


def test_un_turno_per_volta(aperta):
    file = aperta[1].file
    with occupa(file), pytest.raises(TrattativaOccupata), occupa(file):
        pass
    # Il secondo non ha tolto il lucchetto del primo per sbaglio, e alla fine non ne resta nessuno.
    assert not file.with_suffix(LUCCHETTO).exists()


def test_dal_registro_si_risale_a_ogni_chiamata(raccolta, archivio):  # noqa: F811
    """Con il client vero e la rete finta: numeri giusti anche dopo un guasto e una ripresa."""
    trattativa = Trattativa.comincia(SCENARIO)
    registro = Registro.comincia(raccolta, "numeri", trattativa, MODELLO_MERCANTE)
    svendita, giusta = (come_la_scrive(v["scheda"]) for v in (SVENDITA, GIUSTA))
    rete = ReteFinta(risposta_ok(testo=giusta), risposta_ok(testo=svendita), risposta_errore(402))
    finto = client(rete, raccolta, MODELLO_MERCANTE)
    fai_turno(trattativa, MESSAGGI[0], MONDO.catalogo, finto, registro=registro)
    with pytest.raises(ModelloNonDisponibile):
        fai_turno(trattativa, MESSAGGI[1], MONDO.catalogo, finto, registro=registro)
    raccolta.chiudi()

    ripresa = RaccoltaRipresa(raccolta.contesto.id, archivio)
    registro, trattativa = Registro.riprendi(registro.file, MODELLO_MERCANTE)
    rete = ReteFinta(risposta_ok(testo=svendita), risposta_ok(testo=giusta))
    fai_turno(
        trattativa, MESSAGGI[1], MONDO.catalogo, client(rete, ripresa, MODELLO_MERCANTE), registro=registro
    )
    prima, seconda = leggi(registro.file).turni
    # Le chiamate 2 e 3 sono del turno interrotto: restano nell'archivio, ma non sono di nessun turno.
    assert (prima.chiamate, seconda.chiamate) == ([1], [4, 5])
    chiamate = {chiamata["numero"]: chiamata for chiamata in leggi_chiamate(raccolta.cartella)}
    assert list(chiamate) == [1, 2, 3, 4, 5]
    assert "troppo bassa" in richiesta_intera(raccolta.cartella, chiamate[5])[1]["content"]
    assert [c["chiamata"] for c in leggi_controlli(raccolta.cartella)] == [1, 2, 4, 5]
    # Chi ha solo la copia comune trova anche la parte giocata dopo la ripresa.
    comune_sua = [file for file in trattative(archivio)][0]
    assert len(leggi(comune_sua).turni) == 1
    ripresa.chiudi()
    assert len(leggi(comune_sua).turni) == 2
    assert leggi_contesto(comune_sua.parent.parent).riepilogo[MODELLO_MERCANTE].chiamate == 5


def test_una_ripresa_in_corso_non_torna_indietro(raccolta, archivio):  # noqa: F811
    """Mentre si gioca, un'altra prova può sincronizzare: la copia comune, più vecchia, non deve vincere."""
    raccolta.chiudi()
    ripresa = RaccoltaRipresa(raccolta.contesto.id, archivio)
    sincronizza(archivio)
    assert leggi_contesto(ripresa.cartella).fine is None


def test_le_statistiche_di_partenza_sono_quelle_vere(raccolta):
    trattativa = Trattativa.comincia(SCENARIO)
    trattativa.statistiche = Statistiche(pazienza=11, fiducia=22, sospetto=33, fretta=44)
    registro = Registro.comincia(raccolta, "umore", trattativa, MODELLO_MERCANTE)
    assert ricostruisci(leggi(registro.file)).statistiche == trattativa.statistiche
