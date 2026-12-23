# L'offerta di una delle due parti: fino a 3 esemplari del mercante, fino a 3 del cliente
# e una somma in monete, positiva se paga il cliente e negativa se paga il mercante (RF-3.6).
# La usano i calcoli dell'economia e la scheda del mercante.

from pydantic import BaseModel, ConfigDict, Field


class Offerta(BaseModel):
    """Un'offerta sul tavolo; gli esemplari sono indicati con il loro identificativo.

    Tutti i campi vanno scritti, anche vuoti: con un valore predefinito il modello potrebbe saltarli.
    """

    model_config = ConfigDict(extra="forbid")

    oggetti_mercante: list[str] = Field(max_length=3)
    oggetti_cliente: list[str] = Field(max_length=3)
    monete: int
