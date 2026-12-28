# Prove sul turno intero, con il modello finto: i nuovi tentativi, il rifiuto imposto, la chiusura
# dopo 30 turni e ciò che resta salvato di ogni scheda scartata.

import json

import pytest

import turno as turno_modulo
from cliente_regole import MossaNonValida
from giornata import carica_elenchi
from mercante import carica_mercante
from modelli import MODELLO_MERCANTE, ModelloNonDisponibile, Token, costo_in_dollari
from modello_finto import ClientModelliFinto
from mondo import carica_mondo
from offerta import Offerta
from prova_mercante import con_molti_soldi
from scenario import crea_scenario
from trattativa import TURNI_MASSIMI, MessaggioCliente, Trattativa
from turno import RILEGGI, SENZA_OFFERTA, fai_turno

MONDO = carica_mondo()
SCENARIO = con_molti_soldi(crea_scenario(101, MONDO, carica_mercante(MONDO), carica_elenchi(MONDO)))
CERCATO = SCENARIO.cliente.obiettivo.id
DI_RISERVA = SCENARIO.mercante.congedo_di_riserva
TOKEN = {"entrata": 5000, "cache": 4000, "uscita": 350}
ESEMPIO = ClientModelliFinto("turno_esempio").risposte[0]["scheda"]


def voce(azione="conversa", monete=None, battuta="Vediamo.", **campi):
    """Una risposta del modello finto: una scheda con questi campi."""
    offerta = None
    if monete is not None:
        offerta = {"oggetti_mercante": [CERCATO], "oggetti_cliente": [], "monete": monete}
    base = {"azione": azione, "offerta": offerta, "battuta": battuta, "variazioni_stato": []}
    return {"scheda": {**ESEMPIO, **base, **campi}, "token": TOKEN}


def congedo(testo):
    return {"testo": testo, "token": {"entrata": 400, "cache": 0, "uscita": 60}}


SVENDITA = voce("controfferta", 1, "{oggetti_miei} a {prezzo}.")
GIUSTA = voce("controfferta", 900, "{oggetti_miei} a {prezzo}.")
MALFORMATA = {"testo": '{"detto_dal_cliente": "Offre', "token": TOKEN}


def modello(*risposte):
    """Un modello finto che risponde con queste schede, invece di leggerle da un file."""
    finto = ClientModelliFinto("turno_esempio")
    finto.risposte = list(risposte)
    return finto


def in_monete(monete, testo="Allora?"):
    offerta = Offerta(oggetti_mercante=[CERCATO], oggetti_cliente=[], monete=monete)
    return MessaggioCliente(testo=testo, offerta=offerta)


@pytest.fixture
def trattativa():
    return Trattativa.comincia(SCENARIO)


def gioca(trattativa, finto, messaggio=None, **opzioni):
    return fai_turno(
        trattativa, messaggio or MessaggioCliente(testo="Allora?"), MONDO.catalogo, finto, **opzioni
    )


def a_voce(dette, cliente=(), azione="conversa", **campi):
    """Una scheda in cui il mercante ha ricavato questa offerta dalle parole del cliente."""
    letta = {"oggetti_mercante": [CERCATO], "oggetti_cliente": list(cliente), "monete": dette}
    return voce(azione, offerta_del_cliente=letta, **campi)


def ultimo_errore(finto):
    """La sezione con l'errore dell'ultima richiesta mandata."""
    return finto.richieste[-1][1]["content"].split("<errore>\n")[1].split("\n</errore>")[0]


def test_turno_senza_errori(trattativa):
    finto = modello(GIUSTA)
    turno = gioca(trattativa, finto)
    assert turno.battuta == "Lo zafferano a 900 monete."
    assert turno.offerta == "Offerta: lo zafferano per 900 monete"
    assert (turno.numero, turno.bloccato, turno.esito) == (1, False, None)
    assert finto.date == 1
    assert "<errore>" not in finto.richieste[0][1]["content"]
    assert len(trattativa.scambi) == 1


def test_accordo_su_un_offerta_a_voce(trattativa):
    detto = MessaggioCliente(testo="Facciamo 900 e me lo porto via.")
    turno = gioca(trattativa, modello(a_voce(900, azione="accetta", monete=900, battuta="Andata.")), detto)
    assert (turno.esito, turno.offerta) == ("accordo", "Accordo: lo zafferano per 900 monete")
    assert trattativa.accordo().monete == 900


def test_nel_dubbio_chiede_e_poi_si_chiude(trattativa):
    # Ripete ciò che ha capito come offerta sua: al cliente basta dire di sì.
    dubbio = voce("controfferta", 900, "Allora {oggetti_miei} per {prezzo}, ho capito bene?")
    turno = gioca(trattativa, modello(dubbio), MessaggioCliente(testo="Novecento per quella roba gialla."))
    assert turno.esito is None
    si = a_voce(900, azione="accetta", monete=900, battuta="Andata.")
    assert gioca(trattativa, modello(si), MessaggioCliente(testo="Sì, quella.")).esito == "accordo"


@pytest.mark.parametrize(
    ("letta", "testo", "problema"),
    [
        (a_voce(200_000), "Te ne do duecentomila.", "ma ne hai"),
        (a_voce(10, ["pugnale"]), "Ti do il pugnale e 10 monete.", "non c'è tra i tuoi oggetti"),
    ],
)
def test_a_voce_non_si_offre_cio_che_non_si_ha(trattativa, letta, testo, problema):
    finto = modello(letta)
    with pytest.raises(MossaNonValida, match=problema) as errore:
        gioca(trattativa, finto, MessaggioCliente(testo=testo))
    # La risposta si è pagata e resta nell'archivio, ma il turno non conta.
    assert errore.value.costo > 0
    assert errore.value.capita.monete == letta["scheda"]["offerta_del_cliente"]["monete"]
    assert len(finto.controlli) == 1
    assert trattativa.scambi == []


PREZZO_RIPETUTO = MessaggioCliente(testo="900 monete e il pugnale? Così ti sto strapagando.")


@pytest.fixture
def con_pochi_soldi(trattativa):
    """Il mercante ha già chiesto 900 monete a un cliente che ne ha 500."""
    cliente = SCENARIO.cliente.model_copy(update={"budget": 500})
    trattativa.scenario = SCENARIO.model_copy(update={"cliente": cliente})
    gioca(trattativa, modello(GIUSTA))
    return trattativa


@pytest.mark.parametrize("altri", [[], ["pugnale"]])
def test_una_critica_al_prezzo_non_ferma_il_cliente(con_pochi_soldi, altri):
    # Anche se il mercante crede che per quella somma voglia dare o avere altro.
    fraintesa = a_voce(900, altri, azione="controfferta", monete=950, battuta="{prezzo}.")
    finto = modello(fraintesa, GIUSTA)
    turno = gioca(con_pochi_soldi, finto, PREZZO_RIPETUTO)
    assert turno.battuta == "Lo zafferano a 900 monete."
    assert turno.scheda.offerta_del_cliente is None
    assert [[errore.regola for errore in c.errori] for c in turno.controlli] == [["lettura"], []]
    assert turno.controlli[0].battuta == ""
    # Gli si chiede di rileggere, senza dirgli che il cliente quelle monete non le ha.
    assert ultimo_errore(finto) == f"- {RILEGGI}"
    assert "500" not in finto.richieste[-1][1]["content"]


def test_se_dopo_la_rilettura_conferma_il_messaggio_non_conta(con_pochi_soldi):
    finto = modello(a_voce(900), a_voce(900, azione="accetta", monete=900, battuta="Andata."))
    with pytest.raises(MossaNonValida, match="ma ne hai 500") as errore:
        gioca(con_pochi_soldi, finto, MessaggioCliente(testo="E va bene, 900."))
    assert errore.value.capita.monete == 900
    # Si sono pagate due risposte.
    assert errore.value.costo == pytest.approx(2 * costo_in_dollari(MODELLO_MERCANTE, Token(**TOKEN)))
    assert len(con_pochi_soldi.scambi) == 1


def test_non_si_rilegge_se_non_serve(con_pochi_soldi, trattativa):
    # Un'altra somma non è il prezzo del mercante: l'ha detta il cliente.
    finto = modello(a_voce(800))
    with pytest.raises(MossaNonValida):
        gioca(con_pochi_soldi, finto, MessaggioCliente(testo="800 e lo prendo."))
    assert finto.date == 1


def test_chi_ha_i_soldi_accetta_senza_riletture(trattativa):
    gioca(trattativa, modello(GIUSTA))
    finto = modello(a_voce(900, azione="accetta", monete=900, battuta="Andata."))
    assert gioca(trattativa, finto, MessaggioCliente(testo="E va bene, 900.")).esito == "accordo"
    assert finto.date == 1


def test_il_congedo_conosce_gli_oggetti_offerti_a_voce(trattativa):
    svendita = a_voce(5, azione="accetta", monete=5, battuta="Andata.")
    finto = modello(svendita, svendita, svendita, congedo("Io mi tengo {zafferano}."))
    turno = gioca(trattativa, finto, MessaggioCliente(testo="Cinque monete."))
    assert (turno.battuta, turno.esito) == ("Io mi tengo lo zafferano.", "rifiuto imposto")


@pytest.mark.parametrize("sbagliate", [1, 2])
def test_una_scheda_giusta_dopo_quelle_sbagliate(trattativa, sbagliate):
    finto = modello(*[SVENDITA] * sbagliate, GIUSTA)
    turno = gioca(trattativa, finto)
    assert turno.battuta == "Lo zafferano a 900 monete."
    assert not turno.bloccato
    assert [bool(controllo.errori) for controllo in turno.controlli] == [True] * sbagliate + [False]
    # Il modello sa che cosa correggere; gli scarti non entrano nella conversazione.
    assert ultimo_errore(finto) == "- l'offerta è troppo bassa per te: chiedi di più."
    assert len(trattativa.scambi) == 1


CITATA = voce("controfferta", 900, "Siamo sui 70 di manifattura: {prezzo}.")


@pytest.mark.parametrize(
    ("prime", "attese"),
    [
        ([], [["numero"], []]),
        # Avvisato una volta, il numero non fa rifare più niente in quel turno.
        ([CITATA, SVENDITA], [["numero"], ["soglia"], []]),
        # All'ultimo tentativo passa anche senza avviso: da solo non chiude la trattativa.
        ([SVENDITA, SVENDITA], [["soglia"], ["soglia"], []]),
    ],
)
def test_un_numero_mai_detto_si_fa_riscrivere_una_volta_sola(trattativa, prime, attese):
    finto = modello(*(prime or [CITATA]), CITATA)
    turno = gioca(trattativa, finto)
    assert [[errore.regola for errore in c.errori] for c in turno.controlli] == attese
    assert (turno.bloccato, turno.esito) == (False, None)
    assert turno.battuta == "Siamo sui 70 di manifattura: 900 monete."
    assert turno.offerta == "Offerta: lo zafferano per 900 monete"
    assert [fatta.testo for fatta in turno.controlli[-1].correzioni if fatta.tipo == "numero passato"] == [
        "70"
    ]


def test_un_numero_gia_letto_si_puo_ripetere(trattativa):
    gioca(trattativa, modello(CITATA, CITATA))
    turno = gioca(trattativa, modello(CITATA))
    assert [errore.regola for errore in turno.controlli[0].errori] == []
    # Un altro numero invece è di nuovo mai detto: ogni turno ha il suo avviso.
    altro = voce("controfferta", 900, "Facciamo 85 di manifattura: {prezzo}.")
    turno = gioca(trattativa, modello(altro, GIUSTA))
    assert [[errore.regola for errore in c.errori] for c in turno.controlli] == [["numero"], []]


def test_tre_schede_sbagliate(trattativa):
    finto = modello(SVENDITA, MALFORMATA, SVENDITA, congedo("Tieniti le monete, io mi tengo {zafferano}."))
    turno = gioca(trattativa, finto, in_monete(1))
    assert turno.bloccato
    assert turno.scheda is None
    assert turno.offerta is None
    assert turno.battuta == "Tieniti le monete, io mi tengo lo zafferano."
    assert trattativa.esito == turno.esito == "rifiuto imposto"
    # Tre schede e il congedo: il massimo di chiamate in un turno (RNF-3).
    assert finto.date == 4
    assert "è troppo poco" in finto.richieste[-1][1]["content"]
    with pytest.raises(ValueError, match="già chiusa"):
        gioca(trattativa, modello(GIUSTA))


@pytest.mark.parametrize("scritto", ["Neanche per 500 monete.", "Sì, va bene.", "La spada corta no.", ""])
def test_congedo_inutilizzabile(trattativa, scritto):
    turno = gioca(trattativa, modello(SVENDITA, SVENDITA, SVENDITA, congedo(scritto)))
    assert turno.battuta == DI_RISERVA
    assert trattativa.esito == "rifiuto imposto"


def test_congedo_che_non_arriva(trattativa, monkeypatch):
    finto = modello(SVENDITA, SVENDITA, SVENDITA)

    def guasto(*argomenti):
        raise ModelloNonDisponibile("rete")

    monkeypatch.setattr(finto, "scrivi_congedo", guasto)
    assert gioca(trattativa, finto).battuta == DI_RISERVA
    assert trattativa.esito == "rifiuto imposto"


def test_un_guasto_del_modello_non_e_un_errore_del_mercante(trattativa, monkeypatch):
    finto = modello()

    def guasto(*argomenti):
        raise ModelloNonDisponibile("rete")

    monkeypatch.setattr(finto, "compila_scheda", guasto)
    with pytest.raises(ModelloNonDisponibile):
        gioca(trattativa, finto)
    # La trattativa resta com'era: si può riprovare.
    assert trattativa.scambi == []
    assert trattativa.esito is None


def test_un_difetto_del_controllore_non_fa_passare_la_scheda(trattativa, monkeypatch):
    def rotto(*argomenti):
        raise KeyError("sorpresa")

    monkeypatch.setattr(turno_modulo, "verifica", rotto)
    finto = modello(GIUSTA, GIUSTA, GIUSTA, congedo("Buona strada."))
    turno = gioca(trattativa, finto)
    assert turno.bloccato
    assert "sorpresa" in turno.controlli[0].errori[0].messaggio
    # Il dettaglio resta nell'archivio e non arriva al modello.
    assert all("sorpresa" not in richiesta[1]["content"] for richiesta in finto.richieste)


def test_ogni_scheda_scartata_resta_con_la_sua_regola(trattativa):
    finto = modello(SVENDITA, voce("caccia", battuta="Fuori di qui."), GIUSTA)
    turno = gioca(trattativa, finto, etichette={"prova": "scarti"})
    assert finto.controlli == turno.controlli
    assert [[e.regola for e in c.errori] for c in turno.controlli] == [["soglia"], ["uscita"], []]
    assert [c.tentativo for c in turno.controlli] == [1, 2, 3]
    # Si pagano anche le schede scartate.
    assert turno.costo() == pytest.approx(3 * costo_in_dollari(MODELLO_MERCANTE, Token(**TOKEN)))
    assert json.loads(turno.controlli[0].model_dump_json())["azione"] == "controfferta"


def test_nella_conversazione_resta_la_battuta_corretta(trattativa):
    finto = modello(voce("controfferta", 900, "Lo zafferano è tuo a {prezzo}."), GIUSTA)
    gioca(trattativa, finto)
    gioca(trattativa, finto)
    # Così il mercante rilegge sé stesso mentre scrive nel modo giusto.
    assert "{zafferano} è tuo a {prezzo}." in finto.richieste[-1][1]["content"]


@pytest.mark.parametrize(
    ("statistica", "punti", "azione", "esito"),
    [("pazienza", -30, "caccia", "cliente cacciato"), ("fretta", 30, "rimanda", "trattativa rimandata")],
)
def test_uscite(trattativa, statistica, punti, azione, esito):
    setattr(trattativa.statistiche, statistica, 20 if punti < 0 else 80)
    cambia = [{"statistica": statistica, "variazione": punti, "motivo": "prova"}]
    turno = gioca(trattativa, modello(voce(azione, variazioni_stato=cambia)))
    assert turno.esito == trattativa.esito == esito


def test_un_offerta_detta_solo_a_voce_non_inganna_il_cliente(trattativa):
    a_voce = voce("rifiuta", battuta="Con quella somma ti do {anello_argento}.")
    turno = gioca(trattativa, modello(a_voce), in_monete(95))
    assert turno.battuta == "Con quella somma ti do l'anello d'argento."
    assert turno.offerta == SENZA_OFFERTA
    # Se prima ne aveva fatta una, il cliente legge che vale ancora.
    gioca(trattativa, modello(GIUSTA))
    assert gioca(trattativa, modello(voce())).offerta == f"{SENZA_OFFERTA}: resta lo zafferano per 900 monete"
    # Quando se ne va non c'è più niente da aspettare.
    trattativa.statistiche.pazienza = 0
    assert gioca(trattativa, modello(voce("caccia"))).offerta is None


def test_accordo(trattativa):
    turno = gioca(trattativa, modello(voce("accetta", 900, "Affare fatto.")), in_monete(900))
    assert turno.esito == "accordo"
    assert turno.offerta == "Accordo: lo zafferano per 900 monete"


def test_accordo_sbagliato_si_rifa_oppure_si_corregge(trattativa):
    sbagliato = voce("accetta", 950, "Affare fatto a {prezzo}.")
    turno = gioca(trattativa, modello(sbagliato, GIUSTA), in_monete(900))
    # Rifacendo il turno si scopre che voleva altro.
    assert [c.azione for c in turno.controlli] == ["accetta", "controfferta"]
    assert turno.esito is None
    turno = gioca(trattativa, modello(sbagliato), in_monete(900), correggi_accordi=True)
    assert turno.battuta == "Affare fatto a 900 monete."
    assert turno.esito == "accordo"


@pytest.fixture
def all_ultimo_turno(trattativa):
    scheda = ClientModelliFinto("turno_esempio").compila_scheda([]).scheda
    ferma = scheda.model_copy(update={"variazioni_stato": []})
    for _ in range(TURNI_MASSIMI - 1):
        trattativa.aggiungi(MessaggioCliente(testo="Allora?"), ferma)
    return trattativa


def test_ultimo_turno_obbedito(all_ultimo_turno):
    finto = modello(voce("rimanda", battuta="Basta così, si è fatto tardi."))
    turno = gioca(all_ultimo_turno, finto)
    assert "<chiusura>" in finto.richieste[0][1]["content"]
    assert turno.numero == TURNI_MASSIMI
    assert turno.esito == "chiusura dopo 30 turni"


def test_ultimo_turno_non_obbedito(all_ultimo_turno):
    finto = modello(voce(), voce(), voce(), congedo("Buona strada."))
    turno = gioca(all_ultimo_turno, finto)
    # Si vede quante volte non ha chiuso come ordinato; poi chiude il codice.
    assert [[e.regola for e in c.errori] for c in turno.controlli] == [["uscita"]] * 3
    assert turno.esito == "rifiuto imposto"
