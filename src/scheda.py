# La scheda del mercante: i dodici campi che il modello compila a ogni turno, dal capire al decidere
# al parlare (RF-3.3). Il codice prende azione e offerta da qui, mai dalla battuta (RF-3.5).
# Lo schema che Mistral impone al modello si ricava da queste classi.

from typing import Literal, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator

from offerta import Offerta
from stato import Variazione

Azione = Literal["accetta", "controfferta", "rifiuta", "conversa", "rimanda", "caccia"]
# Le sole azioni che mettono un'offerta sul tavolo.
AZIONI_CON_OFFERTA = ("accetta", "controfferta")


class Affermazione(BaseModel):
    """Una cosa verificabile detta dal cliente, con il giudizio del mercante: serve a contare le bugie."""

    model_config = ConfigDict(extra="forbid")

    frase: str
    giudizio: Literal["vero", "falso", "non verificabile"]
    motivo: str


class ValoreDichiarato(BaseModel):
    """Quanto il mercante dice a voce che vale un oggetto.

    Se supera il massimo della sua stima è una truffa: il codice la conta da qui, senza leggere la battuta.
    """

    model_config = ConfigDict(extra="forbid")

    oggetto: str
    monete: int


class Scheda(BaseModel):
    """Il ragionamento del mercante in un turno e la mossa che ne esce."""

    # Nessun valore predefinito e nessun campo in più: il modello deve scriverli tutti, e solo questi.
    model_config = ConfigDict(extra="forbid")

    # L'ordine dei campi è quello in cui il modello li scrive: ognuno si appoggia su quelli prima,
    # quindi la battuta sta in fondo, quando la decisione è già presa.
    detto_dal_cliente: str
    # Il cliente parla come gli viene: la sua offerta la ricava il mercante dalle parole. Manca se non ne fa
    # una nuova o se il mercante ha un dubbio, e allora chiede.
    offerta_del_cliente: Offerta | None
    affermazioni: list[Affermazione]
    cosa_vuole_davvero: str
    valutazione: str
    variazioni_stato: list[Variazione]
    strategia: str
    azione: Azione
    offerta: Offerta | None
    valori_dichiarati: list[ValoreDichiarato]
    # Ogni chiamata al modello parte da zero: l'appunto porta al turno dopo ciò che il mercante ha capito
    # adesso. Contiene solo la nota nuova, vuota se non c'è niente da ricordare: a tenere quelle
    # vecchie ci pensa la trattativa.
    appunto: str
    battuta: str

    @model_validator(mode="after")
    def controlla_offerta(self) -> Self:
        """L'offerta c'è con «accetta» e «controfferta», manca con le altre azioni.

        Che l'offerta accettata sia davvero quella del cliente lo verifica il controllore.
        """
        if self.azione in AZIONI_CON_OFFERTA and self.offerta is None:
            raise ValueError(f"l'azione «{self.azione}» richiede un'offerta")
        if self.azione not in AZIONI_CON_OFFERTA and self.offerta is not None:
            raise ValueError(f"l'azione «{self.azione}» non ammette un'offerta")
        return self


class OffertaScritta(BaseModel):
    """Un'offerta come la scrive il modello: chi mette le monete è una parola, non il segno del numero.

    Con il segno sbagliava quando a pagare era lui: diceva «ti do 450 monete» e nell'offerta le chiedeva.
    """

    model_config = ConfigDict(extra="forbid")

    oggetti_mercante: list[str] = Field(max_length=3)
    oggetti_cliente: list[str] = Field(max_length=3)
    # Prima delle monete: chi paga si decide prima di scrivere quanto.
    chi_paga: Literal["cliente", "mercante", "nessuno"]
    monete: int

    @model_validator(mode="after")
    def controlla_chi_paga(self) -> Self:
        """Se ci sono monete qualcuno le mette."""
        if self.chi_paga == "nessuno" and self.monete:
            raise ValueError("con chi_paga «nessuno» le monete sono 0")
        return self

    def in_offerta(self) -> Offerta:
        """L'offerta come la usa il codice, con le monete negative se le mette il mercante."""
        monete = abs(self.monete)
        return Offerta(
            oggetti_mercante=self.oggetti_mercante,
            oggetti_cliente=self.oggetti_cliente,
            monete=-monete if self.chi_paga == "mercante" else monete,
        )

    @classmethod
    def da(cls, offerta: Offerta) -> Self:
        """Il contrario di in_offerta."""
        chi_paga = "cliente" if offerta.monete > 0 else "mercante" if offerta.monete < 0 else "nessuno"
        return cls(
            oggetti_mercante=offerta.oggetti_mercante,
            oggetti_cliente=offerta.oggetti_cliente,
            chi_paga=chi_paga,
            monete=abs(offerta.monete),
        )


class SchedaScritta(Scheda):
    """La scheda come la scrive il modello: uguale a Scheda, tranne le due offerte."""

    offerta_del_cliente: OffertaScritta | None
    offerta: OffertaScritta | None

    def in_scheda(self) -> Scheda:
        """La scheda come la usa il codice."""
        campi = {nome: getattr(self, nome) for nome in Scheda.model_fields}
        for nome in ("offerta_del_cliente", "offerta"):
            campi[nome] = campi[nome].in_offerta() if campi[nome] else None
        return Scheda(**campi)

    @classmethod
    def da(cls, scheda: Scheda) -> Self:
        """Il contrario di in_scheda: serve agli esempi delle istruzioni."""
        campi = {nome: getattr(scheda, nome) for nome in Scheda.model_fields}
        for nome in ("offerta_del_cliente", "offerta"):
            campi[nome] = OffertaScritta.da(campi[nome]) if campi[nome] else None
        return cls(**campi)
