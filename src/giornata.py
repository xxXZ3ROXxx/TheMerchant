# La giornata del mercante: il tempo, gli affari, l'umore e un fatto personale, estratti a sorte
# a ogni trattativa. Tempo e fatto fanno nascere i bisogni; affari e umore spostano di poco
# le statistiche con cui il mercante comincia (passi 2.5 e 2.7 della scaletta).

import random
from pathlib import Path
from typing import Annotated

from pydantic import BaseModel, Field

from mercante import Mercante, Pista, controlla_piste
from mondo import Mondo
from stato import NomeStatistica, Statistiche, Variazione

RADICE = Path(__file__).resolve().parent.parent
FILE_GIORNATA = RADICE / "dati" / "giornata.json"

# Una sola voce non cambia una statistica più di così: la giornata si sente, ma il carattere resta.
Spostamento = Annotated[int, Field(ge=-10, le=10)]


class VoceGiornata(BaseModel):
    """Come vanno gli affari o l'umore, e di quanti punti spostano le statistiche iniziali."""

    descrizione: str
    spostamenti: dict[NomeStatistica, Spostamento]


class ElenchiGiornata(BaseModel):
    """Il contenuto di giornata.json: le voci valgono per qualsiasi mercante."""

    # Il tempo può essere una pista: con la pioggia serve una tenda. Molte voci non hanno oggetti.
    tempo: list[Pista] = Field(min_length=1)
    affari: list[VoceGiornata] = Field(min_length=1)
    umore: list[VoceGiornata] = Field(min_length=1)


class Giornata(BaseModel):
    """La giornata estratta per una trattativa."""

    tempo: Pista
    affari: VoceGiornata
    umore: VoceGiornata
    # Uno dei fatti personali del profilo: è la pista del primo bisogno.
    fatto: Pista


def carica_elenchi(mondo: Mondo, percorso: Path = FILE_GIORNATA) -> ElenchiGiornata:
    """Legge gli elenchi e li controlla, prima da soli e poi rispetto al catalogo."""
    elenchi = ElenchiGiornata.model_validate_json(percorso.read_text(encoding="utf-8"))
    controlla_piste(elenchi.tempo, mondo)
    return elenchi


def estrai_giornata(generatore: random.Random, elenchi: ElenchiGiornata, mercante: Mercante) -> Giornata:
    """Una voce per elenco, più un fatto personale preso dal profilo del mercante."""
    return Giornata(
        tempo=generatore.choice(elenchi.tempo),
        affari=generatore.choice(elenchi.affari),
        umore=generatore.choice(elenchi.umore),
        fatto=generatore.choice(mercante.fatti),
    )


def statistiche_del_giorno(mercante: Mercante, giornata: Giornata) -> Statistiche:
    """Le statistiche del profilo, spostate dagli affari e dall'umore del giorno."""
    variazioni = [
        Variazione(statistica=statistica, variazione=punti, motivo=voce.descrizione)
        for voce in (giornata.affari, giornata.umore)
        for statistica, punti in voce.spostamenti.items()
    ]
    return mercante.statistiche_iniziali.applica(variazioni)
