# Lo scenario: la situazione di partenza di una trattativa, preparata dal codice a partire da
# un seme (RF-2.1). Lo stesso seme dà sempre lo stesso scenario (RF-2.2), così il mercante completo
# e il modello di partenza si possono confrontare sulle stesse situazioni.
# Per ora c'è una sola città, senza eventi.

import random

from pydantic import BaseModel, Field

from economia import (
    COMPETENZA_MASSIMA,
    QUOTA_FISSA,
    Intervallo,
    manifattura_vista,
    monete_per_difetto,
    valore_di_mercato,
)
from giornata import ElenchiGiornata, Giornata, estrai_giornata, statistiche_del_giorno
from mercante import Mercante, Pista
from mondo import Citta, Esemplare, Mondo, TipoOggetto
from stato import Statistiche

CITTA_DI_PARTENZA = "crocevia"
# Circa 6 esemplari su 10 del banco sono del campo del mercante; gli altri li ha presi in permuta.
QUOTA_SUO_CAMPO = 0.6
# Al massimo due bisogni dalla stessa pista, e due tra le merci che il mercante vende di solito.
BISOGNI_PER_GRUPPO = 2
# Il cliente cerca un oggetto che meriti una trattativa.
VALORE_MINIMO_CERCATO = 50
# Il budget rispetto al valore dell'oggetto cercato. È centrato sul valore pieno: in circa metà
# delle partite il cliente può pagare più del valore, nell'altra metà no. Il minimo sta sopra
# la soglia del mercante, che è al massimo metà del valore.
BUDGET_MINIMO = 0.55
BUDGET_MASSIMO = 1.45


class Bisogno(BaseModel):
    """Un oggetto che oggi serve al mercante, con la pista che lo spiega. Il cliente non lo sa."""

    oggetto: TipoOggetto
    pista: str
    # Quanto vale in più per lui: da 0.3 a 0.5, cioè dal 30 al 50%.
    maggiorazione: float = Field(ge=0.3, le=0.5)


class Cliente(BaseModel):
    """Chi tratta con il mercante: gli stessi dati per una persona e per il cliente simulato."""

    competenze: dict[str, int]
    obiettivo: TipoOggetto
    budget: int
    inventario: list[Esemplare]


class Scenario(BaseModel):
    """Tutto ciò che è deciso prima del primo turno, compreso ciò che nessuna delle due parti vede.

    Non si mostra mai intero a un modello: ognuno riceve solo la sua vista (viste.py).
    """

    seme: int
    citta: Citta
    # Il profilo intero, così una trattativa salvata si legge anche se poi il file cambia.
    mercante: Mercante
    giornata: Giornata
    statistiche: Statistiche
    bisogni: list[Bisogno]
    banco: list[Esemplare]
    cliente: Cliente
    # Per ogni esemplare, del banco e del cliente: l'intervallo di manifattura che ciascuno vede
    # e il valore di mercato, che serve solo alle misure.
    visti_dal_mercante: dict[str, Intervallo]
    visti_dal_cliente: dict[str, Intervallo]
    valori: dict[str, int]
    # La formula dei prezzi di questa trattativa. Zero è quella delle prime, che non la salvavano: così si
    # rileggono con le stime di allora.
    quota_fissa: float = 0


def nel_suo_campo(oggetto: TipoOggetto, mercante: Mercante) -> bool:
    """Vero se l'oggetto è di una delle categorie in cui il mercante è esperto."""
    return mercante.competenze[oggetto.categoria] == COMPETENZA_MASSIMA


def crea_esemplare(tipo: TipoOggetto, generatore: random.Random) -> Esemplare:
    """Un esemplare con una manifattura a sorte.

    In uno scenario ogni tipo compare una volta sola, quindi l'id del tipo basta a indicarlo nelle offerte.
    """
    return Esemplare(id=tipo.id, tipo=tipo, manifattura=generatore.randint(10, 100))


def bisogno_ammesso(oggetto: TipoOggetto, pista: Pista, scelti: list[Bisogno], mercante: Mercante) -> bool:
    """Se un oggetto si può aggiungere ai bisogni già scelti, senza ripetersi e senza superare i limiti."""
    if any(bisogno.oggetto == oggetto for bisogno in scelti):
        return False
    della_pista = [bisogno for bisogno in scelti if bisogno.pista == pista.descrizione]
    if len(della_pista) == BISOGNI_PER_GRUPPO:
        return False
    # Ciò che tratta di solito gli manca di rado: lo vende lui.
    del_suo_campo = [bisogno for bisogno in scelti if nel_suo_campo(bisogno.oggetto, mercante)]
    return not nel_suo_campo(oggetto, mercante) or len(del_suo_campo) < BISOGNI_PER_GRUPPO


def estrai_bisogni(
    generatore: random.Random, giornata: Giornata, mercante: Mercante, mondo: Mondo
) -> list[Bisogno]:
    """Da 3 a 5 bisogni: il primo dal fatto del giorno, gli altri anche dal tempo e dagli hobby."""
    quanti = generatore.randint(3, 5)
    piste = [giornata.fatto, giornata.tempo, *mercante.hobby]
    candidati = [(pista, id_oggetto) for pista in piste for id_oggetto in pista.oggetti]
    generatore.shuffle(candidati)
    primo = (giornata.fatto, generatore.choice(giornata.fatto.oggetti))
    scelti: list[Bisogno] = []
    for pista, id_oggetto in [primo, *candidati]:
        oggetto = mondo.trova_tipo(id_oggetto)
        if len(scelti) < quanti and bisogno_ammesso(oggetto, pista, scelti, mercante):
            maggiorazione = round(generatore.uniform(0.3, 0.5), 2)
            scelti.append(Bisogno(oggetto=oggetto, pista=pista.descrizione, maggiorazione=maggiorazione))
    if len(scelti) < quanti:
        raise ValueError(f"il profilo di {mercante.nome} ha troppo poche piste per {quanti} bisogni")
    return scelti


def estrai_banco(
    generatore: random.Random, bisogni: list[Bisogno], mercante: Mercante, mondo: Mondo
) -> list[Esemplare]:
    """Da 10 a 15 esemplari, tutti di tipo diverso e mai un oggetto di cui il mercante ha bisogno."""
    mancanti = [bisogno.oggetto for bisogno in bisogni]
    disponibili = [tipo for tipo in mondo.catalogo if tipo not in mancanti]
    suoi = [tipo for tipo in disponibili if nel_suo_campo(tipo, mercante)]
    altri = [tipo for tipo in disponibili if not nel_suo_campo(tipo, mercante)]
    # Se i bisogni tolgono tipi dal suo campo, il banco si accorcia: conta di più tenere la quota.
    quanti = min(generatore.randint(10, 15), int(len(suoi) / QUOTA_SUO_CAMPO))
    quanti_suoi = round(quanti * QUOTA_SUO_CAMPO)
    scelti = generatore.sample(suoi, quanti_suoi) + generatore.sample(altri, quanti - quanti_suoi)
    # Mescolati, altrimenti l'ordine direbbe al cliente quali oggetti il mercante conosce bene.
    generatore.shuffle(scelti)
    return [crea_esemplare(tipo, generatore) for tipo in scelti]


def estrai_cliente(generatore: random.Random, banco: list[Esemplare], citta: Citta, mondo: Mondo) -> Cliente:
    """Un cliente semplice: esperto di una categoria, con un oggetto da cercare e qualcosa da scambiare."""
    sua_categoria = generatore.choice(mondo.categorie)
    competenze = {
        categoria: generatore.randint(20, 30) if categoria == sua_categoria else generatore.randint(0, 10)
        for categoria in mondo.categorie
    }
    sul_banco = [esemplare.tipo for esemplare in banco]
    # Può capitare un oggetto di cui il mercante ha bisogno: è così che nasce uno scambio.
    fuori_dal_banco = [tipo for tipo in mondo.catalogo if tipo not in sul_banco]
    inventario = [
        crea_esemplare(tipo, generatore)
        for tipo in generatore.sample(fuori_dal_banco, generatore.randint(3, 6))
    ]
    # Che cosa merita una trattativa si decide senza la quota fissa, come nelle prime trattative: così a ogni
    # seme corrisponde ancora lo stesso oggetto cercato, e le prove si possono confrontare.
    senza_quota = {e.id: valore_di_mercato(e, citta, [], quota_fissa=0) for e in banco}
    # Se niente arrivasse al valore minimo, cercherebbe l'oggetto che vale di più.
    minimo = min(VALORE_MINIMO_CERCATO, max(senza_quota.values()))
    cercato = generatore.choice([esemplare for esemplare in banco if senza_quota[esemplare.id] >= minimo])
    budget = valore_di_mercato(cercato, citta, []) * generatore.uniform(BUDGET_MINIMO, BUDGET_MASSIMO)
    return Cliente(
        competenze=competenze,
        obiettivo=cercato.tipo,
        budget=monete_per_difetto(budget),
        inventario=inventario,
    )


def crea_scenario(seme: int, mondo: Mondo, mercante: Mercante, elenchi: ElenchiGiornata) -> Scenario:
    """Prepara la situazione di partenza di una trattativa.

    Tutte le estrazioni vengono dallo stesso generatore: cambiarne l'ordine cambia lo scenario di ogni seme.
    """
    generatore = random.Random(seme)
    citta = mondo.trova_citta(CITTA_DI_PARTENZA)
    giornata = estrai_giornata(generatore, elenchi, mercante)
    bisogni = estrai_bisogni(generatore, giornata, mercante, mondo)
    banco = estrai_banco(generatore, bisogni, mercante, mondo)
    cliente = estrai_cliente(generatore, banco, citta, mondo)
    # Gli intervalli si estraggono qui, una volta sola: un oggetto offerto al turno 3 e di nuovo
    # al turno 7 deve apparire uguale.
    visti_dal_mercante = {}
    visti_dal_cliente = {}
    valori = {}
    for esemplare in banco + cliente.inventario:
        categoria = esemplare.tipo.categoria
        visti_dal_mercante[esemplare.id] = manifattura_vista(
            esemplare.manifattura, mercante.competenze[categoria], generatore
        )
        visti_dal_cliente[esemplare.id] = manifattura_vista(
            esemplare.manifattura, cliente.competenze[categoria], generatore
        )
        valori[esemplare.id] = valore_di_mercato(esemplare, citta, [])
    return Scenario(
        seme=seme,
        citta=citta,
        mercante=mercante,
        giornata=giornata,
        statistiche=statistiche_del_giorno(mercante, giornata),
        bisogni=bisogni,
        banco=banco,
        cliente=cliente,
        visti_dal_mercante=visti_dal_mercante,
        visti_dal_cliente=visti_dal_cliente,
        valori=valori,
        quota_fissa=QUOTA_FISSA,
    )
