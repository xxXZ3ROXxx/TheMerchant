# Il profilo del mercante, letto da dati/mercanti/<nome>.json: identità, modo di parlare,
# hobby, debolezze, tratti, competenze e statistiche iniziali. Il personaggio si cambia
# sostituendo il file, senza toccare il codice (RNF-15).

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


class Hobby(BaseModel):
    """Una passione del mercante e gli oggetti del catalogo che gli possono servire per coltivarla."""

    descrizione: str
    # Una delle due fonti dei bisogni del giorno, con l'hobby come pista; l'altra sono i fatti della giornata.
    oggetti: list[str]


class Mercante(BaseModel):
    """Il profilo fisso del mercante: ciò che non cambia da una trattativa all'altra."""

    nome: str
    # Solo fatti stabili: la giornata, che cambia a ogni trattativa, la prepara lo scenario.
    identita: str
    # A parte, perché la battuta di congedo del rifiuto imposto riceve solo il modo di parlare (RF-4.5).
    come_parla: str
    hobby: list[Hobby]
    debolezze: list[str]
    tratti: Tratti
    competenze: dict[str, Competenza]
    statistiche_iniziali: Statistiche


def controlla_profilo(mercante: Mercante, mondo: Mondo) -> None:
    """Il profilo deve riferirsi al mondo che c'è: una competenza per categoria, hobby con oggetti veri."""
    if set(mercante.competenze) != set(mondo.categorie):
        raise ValueError(
            f"il profilo di {mercante.nome} deve avere una competenza per ogni categoria del mondo"
        )
    id_oggetti = {tipo.id for tipo in mondo.catalogo}
    for hobby in mercante.hobby:
        for id_oggetto in hobby.oggetti:
            if id_oggetto not in id_oggetti:
                raise ValueError(f"l'hobby «{hobby.descrizione}» cita {id_oggetto}, che non è nel catalogo")


def carica_mercante(mondo: Mondo, nome: str = MERCANTE_PREDEFINITO) -> Mercante:
    """Legge il profilo dal suo file e lo controlla, prima da solo e poi rispetto al mondo."""
    percorso = CARTELLA_MERCANTI / f"{nome}.json"
    mercante = Mercante.model_validate_json(percorso.read_text(encoding="utf-8"))
    controlla_profilo(mercante, mondo)
    return mercante
