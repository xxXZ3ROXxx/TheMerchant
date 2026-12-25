# Il profilo del mercante, letto da dati/mercanti/<nome>.json: identità, modo di parlare,
# hobby, fatti personali, debolezze, tratti, competenze e statistiche iniziali. Il personaggio
# si cambia sostituendo il file, senza toccare il codice (RNF-15).

from pathlib import Path
from typing import Annotated

from pydantic import BaseModel, Field

from mondo import Mondo
from stato import Statistiche

RADICE = Path(__file__).resolve().parent.parent
CARTELLA_MERCANTI = RADICE / "dati" / "mercanti"
MERCANTE_PREDEFINITO = "ottone"

# Un tratto del carattere va da 0 a 100, una competenza da 0 a 30.
Tratto = Annotated[int, Field(ge=0, le=100)]
Competenza = Annotated[int, Field(ge=0, le=30)]


class Tratti(BaseModel):
    """I cinque tratti del carattere: arrivano al modello come indicazioni a parole, non come calcoli."""

    avidita: Tratto
    furbizia: Tratto
    permalosita: Tratto
    arroganza: Tratto
    onesta: Tratto


class Pista(BaseModel):
    """Una passione o un fatto del mercante, con gli oggetti del catalogo che gli farebbero comodo.

    Da qui nascono i bisogni: un cliente che coglie la pista può indovinare di che cosa ha bisogno.
    """

    descrizione: str
    oggetti: list[str]


class Mercante(BaseModel):
    """Il profilo fisso del mercante: ciò che non cambia da una trattativa all'altra."""

    nome: str
    # Solo fatti stabili: la giornata, che cambia a ogni trattativa, la prepara lo scenario.
    identita: str
    # A parte, perché la battuta di congedo del rifiuto imposto riceve solo il modo di parlare (RF-4.5).
    come_parla: str
    # Il congedo quando quello scritto dal modello non si può usare o non arriva (RF-4.6).
    congedo_di_riserva: str = Field(min_length=1)
    hobby: list[Pista]
    # I fatti personali tra cui si estrae quello della giornata.
    fatti: list[Pista] = Field(min_length=1)
    debolezze: list[str]
    tratti: Tratti
    competenze: dict[str, Competenza]
    statistiche_iniziali: Statistiche


def controlla_piste(piste: list[Pista], mondo: Mondo) -> None:
    """Gli oggetti collegati a una pista devono esistere nel catalogo."""
    id_oggetti = {tipo.id for tipo in mondo.catalogo}
    for pista in piste:
        for id_oggetto in pista.oggetti:
            if id_oggetto not in id_oggetti:
                raise ValueError(f"la pista «{pista.descrizione}» cita {id_oggetto}, che non è nel catalogo")


def controlla_profilo(mercante: Mercante, mondo: Mondo) -> None:
    """Il profilo deve riferirsi al mondo che c'è: una competenza per categoria, piste con oggetti veri."""
    if set(mercante.competenze) != set(mondo.categorie):
        raise ValueError(
            f"il profilo di {mercante.nome} deve avere una competenza per ogni categoria del mondo"
        )
    controlla_piste(mercante.hobby + mercante.fatti, mondo)
    for fatto in mercante.fatti:
        # Il primo bisogno del giorno viene sempre dal fatto estratto.
        if not fatto.oggetti:
            raise ValueError(f"il fatto «{fatto.descrizione}» deve avere almeno un oggetto")


def carica_mercante(mondo: Mondo, nome: str = MERCANTE_PREDEFINITO) -> Mercante:
    """Legge il profilo dal suo file e lo controlla, prima da solo e poi rispetto al mondo."""
    percorso = CARTELLA_MERCANTI / f"{nome}.json"
    mercante = Mercante.model_validate_json(percorso.read_text(encoding="utf-8"))
    controlla_profilo(mercante, mondo)
    return mercante
