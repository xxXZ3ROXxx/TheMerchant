# Legge l'archivio delle prove senza aprire le risposte: elenca i contesti, li cerca per parola o per tema
# e registra che cosa si è scoperto. Non chiama i modelli e non costa nulla. Si lancia con:
#   uv run python src/mostra_prove.py --cerca memoria
#   uv run python src/mostra_prove.py --id <raccolta> --trovato "Che cosa si è scoperto."

import argparse
from typing import get_args

from archivio import ARCHIVIO, Tema, cerca, concludi, descrivi, leggi_contesti

if __name__ == "__main__":
    argomenti = argparse.ArgumentParser(description="Mostra e cerca le prove con i modelli.")
    argomenti.add_argument(
        "--cerca", default="", help="una parola del titolo, dello scopo o delle conclusioni"
    )
    argomenti.add_argument("--tema", choices=get_args(Tema))
    argomenti.add_argument("--id", help="la raccolta di cui scrivere le conclusioni")
    argomenti.add_argument("--trovato", help="che cosa si è scoperto")
    scelte = argomenti.parse_args()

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
