# Il modello finto: stesse operazioni di ClientModelli, ma le risposte vengono da un file
# in tests/risposte_finte/. Serve a provare tutto il resto del codice senza spendere e
# con risposte sempre uguali.

import json
from pathlib import Path

from modelli import MODELLO_MERCANTE, RispostaModello, Token, costo_in_dollari, leggi_scheda

CARTELLA = Path(__file__).resolve().parent / "risposte_finte"


def come_la_scrive(scheda):
    """La scheda come testo, nella forma del modello.

    Nelle prove le monete hanno il segno, come nel codice; il modello invece dice chi paga.
    """
    scritta = dict(scheda)
    for campo in ("offerta_del_cliente", "offerta"):
        offerta = scheda.get(campo)
        if offerta and "chi_paga" not in offerta:
            monete = offerta["monete"]
            chi_paga = "cliente" if monete > 0 else "mercante" if monete < 0 else "nessuno"
            scritta[campo] = {**offerta, "chi_paga": chi_paga, "monete": abs(monete)}
    return json.dumps(scritta, ensure_ascii=False)


class ClientModelliFinto:
    """Restituisce una dopo l'altra le risposte di un caso, nell'ordine del file."""

    def __init__(self, caso):
        self.caso = caso
        self.risposte = json.loads((CARTELLA / f"{caso}.json").read_text(encoding="utf-8"))
        self.date = 0
        self.richieste = []
        self.controlli = []

    def compila_scheda(self, messaggi, etichetta_cache=None, etichette=None):
        """La prossima risposta, letta come quella di un modello vero: può avere la forma sbagliata."""
        self.richieste.append(messaggi)
        risposta = self._prossima()
        risposta.scheda, risposta.errore_di_forma = leggi_scheda(risposta.testo)
        return risposta

    def scrivi_congedo(self, messaggi, etichette=None):
        """La prossima risposta come battuta di congedo, senza scheda."""
        self.richieste.append(messaggi)
        return self._prossima()

    def segna_controllo(self, controllo):
        """Il giudizio del controllore, tenuto da parte per le prove."""
        self.controlli.append(controllo)

    def _prossima(self):
        # Una chiamata in più del previsto è un errore del codice in prova, e deve vedersi.
        if self.date == len(self.risposte):
            raise AssertionError(f"il caso «{self.caso}» ha solo {len(self.risposte)} risposte")
        voce = self.risposte[self.date]
        self.date += 1
        # La scheda torna testo, com'è quando arriva da Mistral.
        testo = come_la_scrive(voce["scheda"]) if "scheda" in voce else voce["testo"]
        token = Token(**voce["token"])
        return RispostaModello(
            scheda=None,
            errore_di_forma=None,
            testo=testo,
            ragionamento="",
            token=token,
            costo=costo_in_dollari(MODELLO_MERCANTE, token),
            secondi=0,
            secondi_attesa=0,
            invii=1,
            modello="modello finto",
            parametri={},
        )
