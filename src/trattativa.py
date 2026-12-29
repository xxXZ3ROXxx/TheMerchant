# La trattativa in corso: da quale scenario parte, come sta il mercante, che cosa si sono detti
# le due parti. Da qui il costruttore della richiesta prende ciò che cambia a ogni turno.
# Gli appunti del mercante si leggono dalle schede già salvate: il modello ne aggiunge uno
# a ogni turno e non può toccare quelli di prima.

from typing import Literal, Self

from pydantic import BaseModel

from economia import distanza
from offerta import Offerta
from scenario import Scenario
from scheda import Scheda
from stato import Statistiche
from viste import stime_del_mercante

# Oltre questo numero di turni la trattativa si chiude (RF-5.4).
TURNI_MASSIMI = 30

# Come può finire una trattativa (RF-6.3).
Esito = Literal[
    "accordo",
    "uscita del cliente",
    "cliente cacciato",
    "trattativa rimandata",
    "rifiuto imposto",
    "chiusura dopo 30 turni",
]


class MessaggioCliente(BaseModel):
    """Ciò che il cliente manda in un turno."""

    testo: str
    # Solo se il cliente l'ha compilata, o nei copioni delle prove. Chi parla e basta non la scrive: la
    # capisce il mercante, e sta nella sua scheda.
    offerta: Offerta | None = None


class Scambio(BaseModel):
    """Un turno concluso: il messaggio del cliente e la scheda con cui il mercante ha risposto."""

    cliente: MessaggioCliente
    scheda: Scheda

    def offerta_del_cliente(self) -> Offerta | None:
        """L'offerta fatta dal cliente in questo turno: quella compilata, se c'è, o quella capita.

        Se il mercante l'ha accettata e la trattativa va avanti, il cliente non ha confermato: non era sua.
        """
        capita = None if self.scheda.azione == "accetta" else self.scheda.offerta_del_cliente
        return self.cliente.offerta or capita


class Trattativa(BaseModel):
    """Lo stato di una trattativa tra un turno e l'altro."""

    scenario: Scenario
    statistiche: Statistiche
    # Come fa le offerte il cliente: le compila, oppure le dice e il mercante le ricava dalle parole. Si
    # sceglie all'inizio e non cambia, perché il mercante riceve istruzioni e scheda diverse.
    compilate: bool = False
    scambi: list[Scambio] = []
    # Manca finché la trattativa è aperta.
    esito: Esito | None = None

    @classmethod
    def comincia(cls, scenario: Scenario, compilate: bool = False) -> Self:
        """Una trattativa nuova, con una copia delle statistiche del giorno: quelle dello scenario restano."""
        return cls(scenario=scenario, statistiche=scenario.statistiche.model_copy(), compilate=compilate)

    def aggiungi(self, messaggio: MessaggioCliente, scheda: Scheda) -> None:
        """Chiude un turno: conserva lo scambio e applica le variazioni scelte dal mercante."""
        self.scambi.append(Scambio(cliente=messaggio, scheda=scheda))
        self.statistiche = self.statistiche.applica(scheda.variazioni_stato)

    def ultimo_turno(self) -> bool:
        """Vero se il turno che comincia è l'ultimo concesso: il mercante deve chiudere."""
        return len(self.scambi) + 1 >= TURNI_MASSIMI

    def chiudi(self, esito: Esito) -> None:
        """Segna come è finita la trattativa: dopo non ci sono altri turni."""
        self.esito = esito

    def da_confermare(self) -> bool:
        """Vero se il mercante ha appena accettato a voce e il cliente deve ancora dire se era un sì."""
        return not self.esito and bool(self.scambi) and self.scambi[-1].scheda.azione == "accetta"

    def appunti(self) -> list[str]:
        """Le note che il mercante si è lasciato, dalla prima all'ultima."""
        return [scambio.scheda.appunto for scambio in self.scambi]

    def ultima_del_mercante(self) -> Offerta | None:
        """L'ultima offerta fatta dal mercante; resta valida anche dopo un rifiuto o una divagazione."""
        for scambio in reversed(self.scambi):
            if scambio.scheda.offerta:
                return scambio.scheda.offerta
        return None

    def ultima_del_cliente(self) -> Offerta | None:
        """L'ultima offerta fatta dal cliente nei turni conclusi."""
        for scambio in reversed(self.scambi):
            if scambio.offerta_del_cliente():
                return scambio.offerta_del_cliente()
        return None

    def accordo(self) -> Offerta | None:
        """L'offerta su cui si sono accordati, oppure None se non c'è stato un accordo."""
        # Chiunque abbia detto di sì, è l'ultima offerta della scheda: se accetta il mercante, la sua
        # scheda riporta quella del cliente; se accetta il cliente, dice di sì a quella del mercante.
        return self.ultima_del_mercante() if self.esito == "accordo" else None

    def distanze(self, messaggio: MessaggioCliente) -> list[float | None]:
        """Turno per turno, quante monete separano le due ultime offerte.

        La distanza si misura quando il cliente ha parlato e il mercante deve ancora rispondere;
        vale None finché una delle due parti non ha fatto un'offerta. Il turno che comincia c'è solo se
        l'offerta è già compilata: una detta a voce si conosce dopo la risposta del mercante.
        """
        stime = stime_del_mercante(self.scenario)
        distanze = []
        mia = sua = None
        for scambio in self.scambi:
            sua = scambio.offerta_del_cliente() or sua
            distanze.append(distanza(mia, sua, stime) if mia and sua else None)
            mia = scambio.scheda.offerta or mia
        if messaggio.offerta:
            distanze.append(distanza(mia, messaggio.offerta, stime) if mia else None)
        return distanze
