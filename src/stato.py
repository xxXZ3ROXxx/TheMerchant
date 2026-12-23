# Le quattro statistiche del mercante, il suo umore durante la trattativa. Le variazioni
# le decide il modello nella scheda; il codice le tiene nei limiti e segnala le uscite
# obbligate (RF-5.1, RF-5.2, RF-5.3).

from typing import Literal, Self

from pydantic import BaseModel, ConfigDict, Field

NomeStatistica = Literal["pazienza", "fiducia", "sospetto", "fretta"]
# In un turno una statistica non cambia più di così: un errore del modello non può azzerarla.
VARIAZIONE_MASSIMA = 30


class Variazione(BaseModel):
    """La variazione di una statistica decisa dal modello, con il suo motivo."""

    model_config = ConfigDict(extra="forbid")

    statistica: NomeStatistica
    variazione: int
    motivo: str


class Statistiche(BaseModel):
    """Pazienza, fiducia, sospetto e fretta del mercante, ognuna tra 0 e 100."""

    pazienza: int = Field(ge=0, le=100)
    fiducia: int = Field(ge=0, le=100)
    sospetto: int = Field(ge=0, le=100)
    fretta: int = Field(ge=0, le=100)

    def applica(self, variazioni: list[Variazione]) -> Self:
        """Le statistiche dopo le variazioni del turno.

        Restituisce statistiche nuove e lascia uguali quelle di prima, che il registro salva accanto.
        """
        nuove = self.model_dump()
        for nome, valore in nuove.items():
            # Più variazioni della stessa statistica si sommano; il totale si limita a 30 punti (RF-5.2).
            totale = sum(scelta.variazione for scelta in variazioni if scelta.statistica == nome)
            totale = max(-VARIAZIONE_MASSIMA, min(VARIAZIONE_MASSIMA, totale))
            nuove[nome] = max(0, min(100, valore + totale))
        return self.model_validate(nuove)

    def uscita_obbligata(self) -> Literal["caccia", "rimanda"] | None:
        """L'azione imposta dalle statistiche: «caccia» a pazienza 0, «rimanda» a fretta 100, o nessuna."""
        # Se arrivano insieme prevale la pazienza persa: è l'uscita che dice di più sul mercante.
        if self.pazienza == 0:
            return "caccia"
        if self.fretta == 100:
            return "rimanda"
        return None
