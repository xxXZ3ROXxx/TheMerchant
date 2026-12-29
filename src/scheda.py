# La scheda del mercante: i dodici campi che il modello compila a ogni turno, dal capire al decidere
# al parlare (RF-3.3). Il codice prende azione e offerta da qui, mai dalla battuta (RF-3.5).
# Lo schema che Mistral impone al modello si ricava da queste classi.

from typing import Literal, Self

from pydantic import BaseModel, ConfigDict, Field, create_model, model_validator

from offerta import OGGETTI_MASSIMI, Offerta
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


class LatoMercante(BaseModel):
    """Che cosa mette sul tavolo il mercante."""

    model_config = ConfigDict(extra="forbid")

    oggetti: list[str] = Field(max_length=OGGETTI_MASSIMI)
    monete_che_dai: int = Field(ge=0)


class LatoCliente(BaseModel):
    """Che cosa mette sul tavolo il cliente."""

    model_config = ConfigDict(extra="forbid")

    oggetti: list[str] = Field(max_length=OGGETTI_MASSIMI)
    monete_che_ricevi: int = Field(ge=0)


class OffertaScritta(BaseModel):
    """Un'offerta come la scrive il modello: i due lati del tavolo, con le stesse parole con cui lo legge.

    Le monete stanno insieme agli oggetti di chi le dà, e il nome del campo dice in che direzione vanno.
    Quando si chiamavano «monete» da tutte e due le parti, il modello a volte ragionava giusto, «do la tenda
    e 1457 monete», e poi scriveva la cifra accanto all'oggetto del cliente.
    """

    model_config = ConfigDict(extra="forbid")

    tu_metti: LatoMercante
    il_cliente_mette: LatoCliente

    @model_validator(mode="after")
    def controlla_monete(self) -> Self:
        """Le monete le dà una parte sola."""
        if self.tu_metti.monete_che_dai and self.il_cliente_mette.monete_che_ricevi:
            raise ValueError("le monete le dà uno solo dei due: scrivi la differenza, e 0 per l'altro")
        return self

    def in_offerta(self) -> Offerta:
        """L'offerta come la usa il codice, con le monete negative se le mette il mercante."""
        return Offerta(
            oggetti_mercante=self.tu_metti.oggetti,
            oggetti_cliente=self.il_cliente_mette.oggetti,
            monete=self.il_cliente_mette.monete_che_ricevi - self.tu_metti.monete_che_dai,
        )

    @classmethod
    def da(cls, offerta: Offerta) -> Self:
        """Il contrario di in_offerta."""
        return cls(
            tu_metti=LatoMercante(oggetti=offerta.oggetti_mercante, monete_che_dai=max(0, -offerta.monete)),
            il_cliente_mette=LatoCliente(
                oggetti=offerta.oggetti_cliente, monete_che_ricevi=max(0, offerta.monete)
            ),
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


# Che cosa scrive il modello quando il cliente compila la sua offerta: gli stessi campi, senza quello in cui
# la ricaverebbe dalle parole. Si costruisce da SchedaScritta, così le due forme non si allontanano.
SchedaSenzaLettura = create_model(
    "SchedaSenzaLettura",
    __config__=ConfigDict(extra="forbid"),
    **{
        nome: (campo.annotation, campo)
        for nome, campo in SchedaScritta.model_fields.items()
        if nome != "offerta_del_cliente"
    },
)
