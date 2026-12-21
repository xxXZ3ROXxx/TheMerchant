# Stampa lo scenario di uno o più semi, per leggerlo a mano (passo 2.5 della scaletta): prima ciò
# che nessuna delle due parti vede, poi la vista del mercante e quella del cliente.
# Si lancia dalla radice del progetto con: uv run python src/mostra_scenario.py 1 2 3

import argparse

from giornata import carica_elenchi
from mercante import carica_mercante
from mondo import carica_mondo
from scenario import Scenario, crea_scenario
from viste import EsemplareVisto, VistaCliente, VistaMercante, vista_cliente, vista_mercante


def stampa_esemplari(titolo: str, esemplari: list[EsemplareVisto]) -> None:
    """Una riga per esemplare, con i due intervalli visti da chi guarda."""
    print(f"  {titolo}")
    for visto in esemplari:
        manifattura = f"{visto.manifattura[0]}-{visto.manifattura[1]}"
        prezzo = f"{visto.stima[0]}-{visto.stima[1]}"
        print(f"    {visto.tipo.nome:<26} manifattura {manifattura:>7}   stima {prezzo:>10}")


def stampa_valori_veri(scenario: Scenario) -> None:
    """Manifatture e valori veri, con le statistiche iniziali: li conosce solo il codice."""
    statistiche = ", ".join(f"{nome} {valore}" for nome, valore in scenario.statistiche)
    print("VALORI VERI")
    print(f"  Statistiche iniziali: {statistiche}")
    for titolo, esemplari in (("Banco", scenario.banco), ("Inventario", scenario.cliente.inventario)):
        print(f"  {titolo}")
        for esemplare in esemplari:
            valore = scenario.valori[esemplare.id]
            print(f"    {esemplare.tipo.nome:<26} manifattura {esemplare.manifattura:>7}   vale {valore:>11}")


def stampa_vista_mercante(vista: VistaMercante) -> None:
    """La giornata, i bisogni e il banco come li vede il mercante."""
    print("IL MERCANTE VEDE")
    print(f"  Città: {vista.citta}")
    print(f"  Giornata: {'; '.join(vista.giornata)}")
    print("  Bisogni")
    for bisogno in vista.bisogni:
        print(f"    {bisogno.oggetto.nome:<26} +{bisogno.maggiorazione:.0%}   {bisogno.pista}")
    stampa_esemplari("Banco", vista.banco)


def stampa_vista_cliente(vista: VistaCliente) -> None:
    """L'obiettivo, il budget e gli oggetti come li vede il cliente."""
    competenze = ", ".join(f"{categoria} {valore}" for categoria, valore in vista.competenze.items())
    print("IL CLIENTE VEDE")
    print(f"  Cerca: {vista.obiettivo.nome}   Budget: {vista.budget}")
    print(f"  Competenze: {competenze}")
    stampa_esemplari("Banco", vista.banco)
    stampa_esemplari("Inventario", vista.inventario)


if __name__ == "__main__":
    argomenti = argparse.ArgumentParser(description="Stampa lo scenario di uno o più semi.")
    argomenti.add_argument("semi", nargs="+", type=int, help="i semi da mostrare, per esempio 1 2 3")
    mondo = carica_mondo()
    mercante = carica_mercante(mondo)
    elenchi = carica_elenchi(mondo)
    for seme in argomenti.parse_args().semi:
        scenario = crea_scenario(seme, mondo, mercante, elenchi)
        print(f"=== Seme {seme} ===")
        stampa_valori_veri(scenario)
        stampa_vista_mercante(vista_mercante(scenario))
        stampa_vista_cliente(vista_cliente(scenario))
        print()
