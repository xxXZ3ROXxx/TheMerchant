# Legge l'archivio delle prove senza aprire le risposte: elenca i contesti, li cerca per parola o per tema
# e registra che cosa si è scoperto. Non chiama i modelli e non costa nulla. Con --sincronizza porta su
# questo computer le prove degli altri. Si lancia con:
#   uv run python src/mostra_prove.py --cerca memoria
#   uv run python src/mostra_prove.py --id <raccolta> --trovato "Che cosa si è scoperto."

import argparse
from typing import get_args

from archivio import ARCHIVIO, Tema, cerca, concludi, descrivi, leggi_contesti, sincronizza

if __name__ == "__main__":
    argomenti = argparse.ArgumentParser(description="Mostra e cerca le prove con i modelli.")
    argomenti.add_argument(
        "--cerca", default="", help="una parola del titolo, dello scopo o delle conclusioni"
    )
    argomenti.add_argument("--tema", choices=get_args(Tema))
    argomenti.add_argument("--id", help="la raccolta di cui scrivere le conclusioni")
    argomenti.add_argument("--trovato", help="che cosa si è scoperto")
    argomenti.add_argument(
        "--sincronizza", action="store_true", help="scambia le prove con la cartella comune"
    )
    scelte = argomenti.parse_args()

    if scelte.sincronizza:
        prima = len(leggi_contesti())
        if sincronizza() is None:
            raise SystemExit(f"Cartella comune non raggiunta: controlla Drive e {ARCHIVIO.file_comune}")
        print(
            f"Prove sincronizzate: {len(leggi_contesti())}, {len(leggi_contesti()) - prima} nuove nell'elenco"
        )
        raise SystemExit

    if scelte.id and scelte.trovato:
        concludi(scelte.id, scelte.trovato)
    contesti = leggi_contesti()
    for contesto in cerca(contesti, scelte.id or scelte.cerca, scelte.tema):
        print(descrivi(contesto) + "\n")
    senza_conclusione = [contesto.id for contesto in contesti if contesto.trovato is None]
    if senza_conclusione:
        print(f"Senza conclusioni: {', '.join(senza_conclusione)}")
    if not contesti:
        print(f"Nessuna prova in {ARCHIVIO.cartella}")
