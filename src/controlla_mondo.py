# Controllo del file del mondo (passi 2.2 e 2.3 della scaletta): legge dati/mondo.json,
# conta i tipi di oggetto per categoria e stampa la tabella dei fattori delle città.
# Si lancia dalla radice del progetto con: uv run python src/controlla_mondo.py

from collections import Counter

from mondo import Mondo, carica_mondo


def stampa_conteggi(mondo: Mondo) -> None:
    """Quanti tipi di oggetto ci sono in ogni categoria, e in tutto."""
    conteggi = Counter(tipo.categoria for tipo in mondo.catalogo)
    print("Tipi di oggetto per categoria")
    for categoria in mondo.categorie:
        print(f"  {categoria:<16} {conteggi[categoria]:>2}")
    print(f"  {'Totale':<16} {len(mondo.catalogo):>2}")


def stampa_fattori(mondo: Mondo) -> None:
    """La tabella dei fattori di prezzo: una riga per categoria, una colonna per città."""
    print("Fattori di prezzo delle città")
    intestazione = "".join(f"{citta.nome:>14}" for citta in mondo.citta)
    print(f"  {'':<16}{intestazione}")
    for categoria in mondo.categorie:
        valori = "".join(f"{citta.fattore(categoria):>14.2f}" for citta in mondo.citta)
        print(f"  {categoria:<16}{valori}")


if __name__ == "__main__":
    mondo = carica_mondo()
    stampa_conteggi(mondo)
    print()
    stampa_fattori(mondo)
