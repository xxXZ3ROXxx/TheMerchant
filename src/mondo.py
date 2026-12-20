# Il mondo del mercato simulato: catalogo, città ed eventi letti da dati/mondo.json.
# Il file si modifica a mano, quindi qui viene controllato prima dell'uso: un errore
# nel file ferma il programma con un messaggio che indica il campo sbagliato.

from pathlib import Path
from typing import Literal, Self

from pydantic import BaseModel, Field, model_validator

RADICE = Path(__file__).resolve().parent.parent
FILE_MONDO = RADICE / "dati" / "mondo.json"


class TipoOggetto(BaseModel):
    """Una voce del catalogo. La rarità descrive l'oggetto e non entra nei calcoli."""

    id: str
    nome: str
    articolo: str
    categoria: str
    # Il valore in monete di un esemplare con manifattura 100.
    prezzo_base: int = Field(gt=0)
    rarita: Literal["comune", "non comune", "rara"]
    statistica: Literal["danno", "difesa", "presa", "gittata"] | None
    tratto: str | None


class Citta(BaseModel):
    """Una delle città del mercato, con un fattore di prezzo per ogni categoria."""

    id: str
    nome: str
    fattori: dict[str, float]

    def fattore(self, categoria: str) -> float:
        """Il fattore di prezzo della città per una categoria: 1 non cambia nulla, 1,2 aggiunge il 20%."""
        return self.fattori[categoria]


class Evento(BaseModel):
    """Un evento possibile: in corso cambia i prezzi di oggi, una notizia quelli di domani."""

    id: str
    nome: str
    tipo: Literal["in corso", "notizia"]
    # Le chiavi sono categorie oppure id di oggetti: la siccità tocca due oggetti,
    # le voci di guerra due categorie con fattori diversi.
    fattori: dict[str, float]
    # Come l'evento viene raccontato a chi ne è al corrente.
    frase: str


class Esemplare(BaseModel):
    """Un oggetto concreto, sul banco del mercante o nell'inventario del cliente."""

    id: str
    tipo: TipoOggetto
    manifattura: int = Field(ge=10, le=100)


class Mondo(BaseModel):
    """Tutto il contenuto di mondo.json, controllato anche nei riferimenti tra le sue parti."""

    categorie: list[str]
    catalogo: list[TipoOggetto]
    citta: list[Citta]
    eventi: list[Evento]

    @model_validator(mode="after")
    def controlla_riferimenti(self) -> Self:
        """Categorie, città ed eventi devono riferirsi a cose che esistono nel file."""
        categorie = set(self.categorie)
        id_oggetti = {tipo.id for tipo in self.catalogo}
        if len(id_oggetti) != len(self.catalogo):
            raise ValueError("nel catalogo due oggetti hanno lo stesso id")
        for tipo in self.catalogo:
            if tipo.categoria not in categorie:
                raise ValueError(f"l'oggetto {tipo.id} ha una categoria sconosciuta: {tipo.categoria}")
        for citta in self.citta:
            if set(citta.fattori) != categorie:
                raise ValueError(f"la città {citta.id} deve avere un fattore per ogni categoria")
        for evento in self.eventi:
            for chiave in evento.fattori:
                if chiave not in categorie and chiave not in id_oggetti:
                    raise ValueError(
                        f"l'evento {evento.id} tocca {chiave}: non è una categoria né un oggetto"
                    )
        return self

    def trova_tipo(self, id_tipo: str) -> TipoOggetto:
        """La voce del catalogo con questo id."""
        for tipo in self.catalogo:
            if tipo.id == id_tipo:
                return tipo
        raise KeyError(f"nel catalogo non c'è l'oggetto {id_tipo}")

    def trova_citta(self, id_citta: str) -> Citta:
        """La città con questo id."""
        for citta in self.citta:
            if citta.id == id_citta:
                return citta
        raise KeyError(f"non c'è la città {id_citta}")

    def trova_evento(self, id_evento: str) -> Evento:
        """L'evento con questo id."""
        for evento in self.eventi:
            if evento.id == id_evento:
                return evento
        raise KeyError(f"non c'è l'evento {id_evento}")


def carica_mondo(percorso: Path = FILE_MONDO) -> Mondo:
    """Legge e controlla il file del mondo; se qualcosa non va, Pydantic dice quale campo."""
    return Mondo.model_validate_json(percorso.read_text(encoding="utf-8"))
