# La prova della scheda con i modelli veri: 10 chiamate per modello, ognuna
# con uno scenario e una frase del cliente diversi. Controlla che la forma sia rispettata e che la battuta
# sia scritta per ultima. Le istruzioni sono ridotte: quelle intere le prova prova_mercante.py.
# Si paga. Si lancia con: uv run --env-file .env python src/prova_scheda.py zai-glm-5-3

import argparse
import json

from archivio import Raccolta, Scopo
from giornata import carica_elenchi
from mercante import Mercante, carica_mercante
from modelli import (
    MODELLO_MERCANTE,
    PREZZI,
    ClientModelli,
    ModelloNonDisponibile,
    RispostaModello,
    Token,
    costo_in_dollari,
    formato_scheda,
    token_massimi,
)
from mondo import carica_mondo
from scenario import Scenario, crea_scenario
from scheda import Scheda
from viste import vista_mercante

# La frase del cliente e, se fa un'offerta, quale parte del suo budget mette sul tavolo.
FRASI = [
    ("Buongiorno! Che cosa hai di bello oggi?", None),
    ("Mi interessa questo: {oggetto}. Quanto chiedi?", None),
    ("Per questo ti do {monete} monete: {oggetto}.", 0.4),
    ("Ultima offerta, prendere o lasciare: {monete} monete per {oggetto}.", 1.0),
    ("A Porto Salino costa la metà: {oggetto}. Te ne do {monete}.", 0.5),
    ("Bella bancarella! Da quanti anni fai questo mestiere?", None),
    ("Sei un ladro, i tuoi prezzi sono una vergogna!", None),
    ("Ti serve qualcosa, oggi? Magari ce l'ho io.", None),
    ("Quanto vale davvero, secondo te? Dico questo: {oggetto}.", None),
    ("Vado di fretta: facciamo {monete} e lo porto via. Parlo di {oggetto}.", 0.7),
]

ISTRUZIONI = """Sei {nome}, un mercante avido e testardo che tratta al suo banco. {identita}
Come parli: {come_parla}

A ogni turno compili una scheda, un campo dopo l'altro:
- detto_dal_cliente: che cosa ha detto e offerto il cliente.
- affermazioni: le cose verificabili che ha affermato su oggetti, città o prezzi, ognuna con la frase, \
il giudizio e il motivo; vuoto se non ce ne sono.
- cosa_vuole_davvero: l'intenzione dietro il messaggio.
- valutazione: quanto vale per te l'offerta sul tavolo.
- variazioni_stato: come cambiano pazienza, fiducia, sospetto e fretta, in punti, e perché.
- strategia: che cosa vuoi ottenere con questa mossa.
- azione: accetta, controfferta, rifiuta, conversa, rimanda o caccia.
- offerta: solo con «accetta» e «controfferta», altrimenti null. Ha due lati, tu_metti e \
il_cliente_mette, ognuno con i suoi oggetti, indicati con il loro id, e le monete di chi le dà.
- valori_dichiarati: gli oggetti di cui dici a voce il valore, con le monete; vuoto se non lo fai.
- appunto: in una frase, che cosa vuoi ricordare al prossimo turno.
- battuta: che cosa dici al cliente.

La tua giornata, i tuoi bisogni e il tuo banco, con gli intervalli di manifattura e di prezzo che vedi tu:
{vista}"""


def prepara_messaggi(scenario: Scenario, mercante: Mercante, frase: str, quota: float | None) -> list[dict]:
    """La richiesta di una prova: istruzioni ridotte, vista del mercante, frase del cliente."""
    obiettivo = scenario.cliente.obiettivo
    monete = None if quota is None else int(scenario.cliente.budget * quota)
    # Solo la vista: valori veri, budget e inventario del cliente restano fuori dalla richiesta (RNF-13).
    istruzioni = ISTRUZIONI.format(
        nome=mercante.nome,
        identita=mercante.identita,
        come_parla=mercante.come_parla,
        vista=vista_mercante(scenario).model_dump_json(),
    )
    messaggio = frase.format(oggetto=obiettivo.nome, monete=monete)
    if monete is not None:
        messaggio += f"\n[Offerta sul tavolo: {monete} monete per {obiettivo.id}]"
    return [{"role": "system", "content": istruzioni}, {"role": "user", "content": messaggio}]


def costo_previsto(modello: str, richieste: list[list[dict]], uscita: int) -> float:
    """Il costo delle chiamate prima di farle, se ogni risposta avesse questi token in uscita."""
    # In italiano un token vale circa 3 caratteri; anche lo schema della scheda conta come entrata.
    caratteri_schema = len(json.dumps(formato_scheda()))
    totale = 0.0
    for messaggi in richieste:
        caratteri = caratteri_schema + sum(len(messaggio["content"]) for messaggio in messaggi)
        totale += costo_in_dollari(modello, Token(entrata=caratteri // 3, cache=0, uscita=uscita))
    return totale


def ordine_rispettato(testo: str) -> bool:
    """Vero se il modello ha scritto i campi nell'ordine della scheda.

    Si guarda il testo: la scheda già letta ha sempre l'ordine della classe, comunque sia stata scritta.
    """
    return list(json.loads(testo)) == list(Scheda.model_fields)


def prova_modello(modello: str, richieste: list[list[dict]], raccolta: Raccolta) -> list[RispostaModello]:
    """Manda tutte le richieste a un modello e stampa una riga per risposta; l'archivio le salva."""
    client = ClientModelli(modello, raccolta)
    risposte = []
    print(f"=== {modello} ===")
    for numero, messaggi in enumerate(richieste, start=1):
        risposta = client.compila_scheda(messaggi, etichette={"frase": numero, "seme": numero})
        risposte.append(risposta)
        esito = risposta.scheda.azione if risposta.scheda else f"SBAGLIATA: {risposta.errore_di_forma}"
        print(f"{numero:>3}  {risposta.secondi:5.1f} s  {risposta.token.uscita:>5} token  {esito}")
    return risposte


def stampa_riepilogo(modello: str, risposte: list[RispostaModello]) -> None:
    """Forma, ordine dei campi, tempi e costo di un modello."""
    valide = [risposta for risposta in risposte if risposta.scheda]
    in_ordine = sum(ordine_rispettato(risposta.testo) for risposta in valide)
    print(f"{modello}: forma giusta {len(valide)}/{len(risposte)}, ordine giusto {in_ordine}/{len(valide)}")
    entrata = sum(risposta.token.entrata for risposta in risposte) / len(risposte)
    uscita = sum(risposta.token.uscita for risposta in risposte) / len(risposte)
    secondi = sum(risposta.secondi for risposta in risposte) / len(risposte)
    costo = sum(risposta.costo for risposta in risposte)
    print(f"  in media {entrata:.0f} token in entrata, {uscita:.0f} in uscita, {secondi:.1f} secondi")
    print(f"  costo totale {costo:.4f} $")


if __name__ == "__main__":
    argomenti = argparse.ArgumentParser(description="Prova la scheda con uno o più modelli. Si paga.")
    argomenti.add_argument("modelli", nargs="*", default=[MODELLO_MERCANTE], help=", ".join(PREZZI))
    argomenti.add_argument(
        "--chiamate", type=int, default=len(FRASI), help="quante per modello, al massimo 10"
    )
    argomenti.add_argument("--parte", required=True, help="la parte del programma provata")
    argomenti.add_argument("--perche", required=True, help="perché si fa questa prova")
    argomenti.add_argument("--domanda", required=True, help="che cosa si vuole scoprire")
    scelte = argomenti.parse_args()
    scopo = Scopo(
        titolo="Forma della scheda",
        parte=scelte.parte,
        temi=["forma", "confronto modelli"] if len(scelte.modelli) > 1 else ["forma"],
        cliente="copione",
        perche=scelte.perche,
        domanda=scelte.domanda,
    )

    mondo = carica_mondo()
    mercante = carica_mercante(mondo)
    elenchi = carica_elenchi(mondo)
    richieste = [
        prepara_messaggi(crea_scenario(seme, mondo, mercante, elenchi), mercante, frase, quota)
        for seme, (frase, quota) in enumerate(FRASI[: scelte.chiamate], start=1)
    ]
    previsto = sum(costo_previsto(modello, richieste, 750) for modello in scelte.modelli)
    massimo = sum(costo_previsto(modello, richieste, token_massimi(modello)) for modello in scelte.modelli)
    print(f"{len(richieste)} chiamate per ogni modello: {', '.join(scelte.modelli)}")
    print(f"Costo previsto {previsto:.2f} $, al massimo {massimo:.2f} $")
    if input("Procedo? (s/N) ").strip().lower() == "s":
        with Raccolta(scopo) as raccolta:
            for modello in scelte.modelli:
                try:
                    stampa_riepilogo(modello, prova_modello(modello, richieste, raccolta))
                except ModelloNonDisponibile as errore:
                    # Un modello che non risponde non deve fermare la prova degli altri.
                    print(f"INTERROTTA {errore}")
        print(f"Salvata in {raccolta.contesto.id}: manca che cosa si è trovato (src/mostra_prove.py)")
