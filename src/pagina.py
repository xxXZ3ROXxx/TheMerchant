# Che cosa il server manda alla pagina web. Come in viste.py, si riempie campo per campo: tutto ciò che arriva
# al browser si può leggere con «Ispeziona», quindi un segreto del mercante non deve nemmeno partire.
# I pensieri si mandano solo a carte scoperte o a trattativa chiusa, i valori veri solo a trattativa chiusa.

from datetime import datetime
from pathlib import Path

from pydantic import BaseModel

from archivio import leggi_contesto
from battuta import con_articolo, detta_dal_cliente
from economia import Intervallo
from modelli import MERCANTI
from mondo import Mondo, TipoOggetto
from offerta import Offerta
from partita import Resoconto, resoconto, si_riprende
from registro import Registrata, RigaTurno, leggi
from richiesta import in_monete
from trattativa import Esito, MessaggioCliente, Trattativa
from viste import EsemplareVisto, vista_cliente


class OggettoInVista(BaseModel):
    """Un oggetto come lo vede chi tratta."""

    # Il nome in codice: serve a chi compila l'offerta.
    id: str
    nome: str
    # «l'anello d'argento»: è ciò che finisce nel messaggio quando si tocca l'oggetto.
    con_articolo: str
    categoria: str
    manifattura: Intervallo
    stima: Intervallo


class OffertaInVista(BaseModel):
    """Un'offerta a parole, dal lato di chi tratta: che cosa prende e che cosa dà, monete comprese."""

    prende: list[str]
    da: list[str]


class Scarto(BaseModel):
    """Una scheda che il controllore ha respinto, e perché."""

    regola: str
    motivo: str


class Pensiero(BaseModel):
    """Il ragionamento del mercante in un turno, per la vista del docente (RNF-8)."""

    ha_capito: str
    offerta_capita: OffertaInVista | None
    affermazioni: list[str]
    vuole_davvero: str
    valutazione: str
    strategia: str
    azione: str
    umore: dict[str, int]
    # Che cosa ha cambiato l'umore in questo turno, con il motivo.
    variazioni: list[str]
    stallo: bool
    scarti: list[Scarto]


class TurnoInVista(BaseModel):
    """Un turno: ciò che si sono detti e, se si può vedere, che cosa pensava il mercante."""

    numero: int
    cliente: str
    # Solo se l'ha compilata e il messaggio non la dice già.
    offerta_cliente: OffertaInVista | None
    battuta: str
    offerta: OffertaInVista | None
    note: list[str]
    pensiero: Pensiero | None


class TrattativaInVista(BaseModel):
    """Tutto ciò che serve a disegnare la pagina, in qualunque momento della trattativa."""

    id: str
    mercante: str
    # Il nome del modello che lo interpreta.
    modello: str
    citta: str
    budget: int
    cercato: str
    esperto: str
    situazione: str
    # Vero se chi tratta compila le sue offerte, falso se le dice a parole.
    compilate: bool
    banco: list[OggettoInVista]
    oggetti: list[OggettoInVista]
    turni: list[TurnoInVista]
    # Il turno dell'ultima offerta del mercante, l'unica che si può accettare; manca se non ce ne sono.
    ultima_offerta: int | None
    # Le due ultime offerte con i nomi in codice, da cui ripartire per compilarne un'altra. Mancano se si
    # tratta a parole: quella del cliente sarebbe ciò che ha capito il mercante, che qui non si dice.
    del_mercante: Offerta | None
    del_cliente: Offerta | None
    # Quante monete mancano a chi tratta per poterla accettare.
    mancano: int
    # Il mercante ha capito un sì, e chi tratta deve ancora dire se lo era.
    da_confermare: bool
    carte_scoperte: bool
    esito: Esito | None
    giudizi: list[str]
    resoconto: Resoconto | None


class VoceStorico(BaseModel):
    """Una trattativa salvata, nell'elenco."""

    id: str
    quando: datetime
    computer: str
    cliente: str
    situazione: str
    modello: str
    compilate: bool
    turni: int
    # Manca se è stata interrotta.
    esito: Esito | None
    guadagno_vero: int | None
    carte_scoperte: bool
    si_riprende: bool


def nome_modello(modello: str) -> str:
    """Il nome da leggere; uno usato solo nelle prove resta con il suo identificativo."""
    return MERCANTI.get(modello, modello)


def id_salvata(file: Path) -> str:
    """Il nome con cui la pagina chiede una trattativa salvata: la raccolta e il registro."""
    return f"{file.parent.parent.name}~{file.stem}"


def offerta_in_vista(offerta: Offerta | None, tipi: dict[str, TipoOggetto]) -> OffertaInVista | None:
    """L'offerta con i nomi degli oggetti; le monete stanno dalla parte di chi le mette."""
    if offerta is None:
        return None
    prende = [con_articolo(tipi[nome]) for nome in offerta.oggetti_mercante]
    da = [con_articolo(tipi[nome]) for nome in offerta.oggetti_cliente]
    if offerta.monete:
        (da if offerta.monete > 0 else prende).append(in_monete(abs(offerta.monete)))
    return OffertaInVista(prende=prende, da=da)


def pensiero(riga: RigaTurno, tipi: dict[str, TipoOggetto]) -> Pensiero | None:
    """La scheda del turno; manca se il turno è bloccato e nessuna scheda andava bene."""
    scheda = riga.scheda
    if scheda is None:
        return None
    return Pensiero(
        ha_capito=scheda.detto_dal_cliente,
        offerta_capita=offerta_in_vista(scheda.offerta_del_cliente, tipi),
        affermazioni=[f"«{una.frase}»: {una.giudizio}, {una.motivo}" for una in scheda.affermazioni],
        vuole_davvero=scheda.cosa_vuole_davvero,
        valutazione=scheda.valutazione,
        strategia=scheda.strategia,
        azione=scheda.azione,
        umore=dict(riga.dopo),
        variazioni=[f"{una.statistica} {una.variazione:+d}: {una.motivo}" for una in scheda.variazioni_stato],
        stallo=riga.stallo,
        scarti=[
            Scarto(regola=errore.regola, motivo=errore.messaggio)
            for controllo in riga.controlli
            for errore in controllo.errori
        ],
    )


def oggetti_in_vista(visti: list[EsemplareVisto]) -> list[OggettoInVista]:
    """Gli oggetti come li vede chi tratta, con gli intervalli al posto dei valori veri."""
    return [
        OggettoInVista(
            id=visto.id,
            nome=visto.tipo.nome,
            con_articolo=con_articolo(visto.tipo),
            categoria=visto.tipo.categoria,
            manifattura=visto.manifattura,
            stima=visto.stima,
        )
        for visto in visti
    ]


def offerta_compilata(messaggio: MessaggioCliente, mondo: Mondo) -> OffertaInVista | None:
    """L'offerta compilata dal cliente; se il messaggio l'ha scritto il programma, la dice già lui."""
    offerta = messaggio.offerta
    if offerta is None or messaggio.testo == detta_dal_cliente(offerta, mondo.catalogo):
        return None
    return offerta_in_vista(offerta, {tipo.id: tipo for tipo in mondo.catalogo})


def mostra(
    identificativo: str, trattativa: Trattativa, registrata: Registrata | None, mondo: Mondo, situazione: str
) -> TrattativaInVista:
    """La trattativa per la pagina. registrata manca finché non si è detto niente."""
    scenario = trattativa.scenario
    vista = vista_cliente(scenario)
    tipi = {tipo.id: tipo for tipo in mondo.catalogo}
    righe = registrata.turni if registrata else []
    note = registrata.note if registrata else []
    chiusa = bool(registrata and registrata.fine)
    scoperte = bool(registrata and registrata.partenza.carte_scoperte)
    ultima = trattativa.ultima_del_mercante()
    con_offerta = [riga.numero for riga in righe if riga.scheda and riga.scheda.offerta]
    return TrattativaInVista(
        id=identificativo,
        mercante=scenario.mercante.nome,
        modello=nome_modello(registrata.partenza.modello) if registrata else "",
        citta=vista.citta,
        budget=vista.budget,
        cercato=con_articolo(vista.obiettivo),
        esperto=max(vista.competenze, key=vista.competenze.get),
        situazione=situazione,
        compilate=trattativa.compilate,
        banco=oggetti_in_vista(vista.banco),
        oggetti=oggetti_in_vista(vista.inventario),
        turni=[
            TurnoInVista(
                numero=riga.numero,
                cliente=riga.cliente.testo,
                offerta_cliente=offerta_compilata(riga.cliente, mondo),
                battuta=riga.battuta,
                offerta=offerta_in_vista(riga.scheda.offerta if riga.scheda else None, tipi),
                note=[nota.testo for nota in note if nota.turno == riga.numero],
                pensiero=pensiero(riga, tipi) if chiusa or scoperte else None,
            )
            for riga in righe
        ],
        ultima_offerta=con_offerta[-1] if con_offerta else None,
        del_mercante=ultima if trattativa.compilate else None,
        del_cliente=trattativa.ultima_del_cliente() if trattativa.compilate else None,
        mancano=max(0, ultima.monete - vista.budget) if ultima else 0,
        da_confermare=trattativa.da_confermare(),
        carte_scoperte=scoperte,
        esito=trattativa.esito,
        giudizi=[nota.testo for nota in note if nota.turno is None],
        resoconto=resoconto(registrata) if chiusa else None,
    )


def voce_storico(file: Path) -> VoceStorico:
    """Una riga dell'elenco delle trattative salvate."""
    registrata = leggi(file)
    partenza, fine = registrata.partenza, registrata.fine
    return VoceStorico(
        id=id_salvata(file),
        quando=partenza.quando,
        computer=partenza.computer,
        cliente=leggi_contesto(file.parent.parent).scopo.cliente,
        situazione=partenza.situazione,
        modello=nome_modello(partenza.modello),
        compilate=partenza.compilate,
        turni=len(registrata.turni),
        esito=fine.esito if fine else None,
        guadagno_vero=fine.guadagno_vero if fine else None,
        carte_scoperte=partenza.carte_scoperte,
        si_riprende=si_riprende(file, registrata),
    )
