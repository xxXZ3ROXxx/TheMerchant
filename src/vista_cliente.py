# Ciò che legge chi tratta, a parole: il banco, i suoi oggetti e che cosa può sapere. Lo usano il terminale
# e le prove con un altro modello come cliente. Riceve solo la vista del cliente: non può svelare niente.

from battuta import con_articolo
from richiesta import in_monete, intervallo
from viste import EsemplareVisto, VistaCliente


def nome_e_categoria(nome: str, categoria: str) -> str:
    """L'inizio di ogni riga, in colonna: la categoria dice in che cosa bisogna intendersene."""
    return f"{nome:<24} {categoria:<16}"


def oggetti(titolo: str, esemplari: list[EsemplareVisto], con_codice: bool = False) -> str:
    """Ogni oggetto con categoria, stato e prezzo stimato, separato dagli altri da una riga vuota.

    Tra parentesi c'è la distanza tra i due estremi della manifattura: più è grande, meno se ne sa.
    con_codice aggiunge il nome per i comandi.
    """
    righe = []
    for visto in esemplari:
        codice = f"{visto.tipo.id:<18} " if con_codice else ""
        inizio = nome_e_categoria(visto.tipo.nome, visto.tipo.categoria)
        basso, alto = visto.manifattura
        manifattura = f"{intervallo(visto.manifattura)} ({alto - basso})"
        righe.append(
            f"  {codice}{inizio} manifattura {manifattura:<12} "
            f"secondo te vale {intervallo(visto.stima)} monete"
        )
    return f"{titolo}\n" + "\n\n".join(righe)


def che_cosa_sai(vista: VistaCliente) -> str:
    """Come si leggono gli intervalli, e in che cosa il cliente è più esperto."""
    esperto = max(vista.competenze, key=vista.competenze.get)
    return (
        "CHE COSA SAI\n  La manifattura va da 10 a 100 e dice in che stato è un oggetto. Vedi solo un "
        "intervallo, con tra parentesi\n  la distanza tra i due estremi; il prezzo è una tua stima e può "
        f"sbagliare.\n  Te ne intendi di più di: {esperto}. La categoria è scritta accanto a ogni oggetto."
    )


def dove_sei(vista: VistaCliente, mercante: str) -> str:
    """Dove si trova chi tratta, quanto può spendere e per che cosa è venuto (RI-2).

    L'oggetto cercato è uno spunto: da lì viene il budget, ma si può trattare su tutto il resto.
    """
    return (
        f"DOVE SEI\n  Sei a {vista.citta}, al banco di {mercante}, con {in_monete(vista.budget)} in tutto.\n"
        f"  Sei venuto per {con_articolo(vista.obiettivo)}, ma puoi trattare su qualsiasi cosa: comprare "
        "altro, scambiare\n  o vendere i tuoi oggetti."
    )


def elenchi(vista: VistaCliente) -> str:
    """Il banco del mercante e gli oggetti del cliente, da rivedere durante la trattativa."""
    return "\n\n".join(
        [oggetti("SUL BANCO", vista.banco), oggetti("I TUOI OGGETTI, che puoi offrire", vista.inventario)]
    )
