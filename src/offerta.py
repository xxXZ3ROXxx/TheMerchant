# L'offerta di una delle due parti: alcuni esemplari del mercante, alcuni del cliente e una somma
# in monete, positiva se paga il cliente e negativa se paga il mercante (RF-3.6).
# La usano i calcoli dell'economia e la scheda del mercante.

from pydantic import BaseModel, ConfigDict, Field

# Quanti oggetti per parte. Il cliente non ne ha mai più di 6; con un limite più basso il mercante prometteva
# a parole l'oggetto che nella scheda non entrava.
OGGETTI_MASSIMI = 6


class Offerta(BaseModel):
    """Un'offerta sul tavolo; gli esemplari sono indicati con il loro identificativo.

    Tutti i campi vanno scritti, anche vuoti: con un valore predefinito il modello potrebbe saltarli.
    """

    model_config = ConfigDict(extra="forbid")

    oggetti_mercante: list[str] = Field(max_length=OGGETTI_MASSIMI)
    oggetti_cliente: list[str] = Field(max_length=OGGETTI_MASSIMI)
    monete: int
