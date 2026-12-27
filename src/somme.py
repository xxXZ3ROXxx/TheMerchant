# Le somme dentro un testo, in cifre o in lettere: servono a leggere i messaggi del cliente e a trovare
# i prezzi che il mercante scrive a mano invece che con un segnaposto.

import re

UNITA = ["", "uno", "due", "tre", "quattro", "cinque", "sei", "sette", "otto", "nove"]
DA_DIECI = [
    "dieci",
    "undici",
    "dodici",
    "tredici",
    "quattordici",
    "quindici",
    "sedici",
    "diciassette",
    "diciotto",
    "diciannove",
]
DECINE = ["venti", "trenta", "quaranta", "cinquanta", "sessanta", "settanta", "ottanta", "novanta"]
# Dopo una di queste parole un numero conta altro, non monete: «trentadue anni», «mille grazie».
NON_SONO_PREZZI = (
    "anni|giorni|notti|settimane|mesi|inverni|estati|ore|minuti|volte|passi|miglia|persone|clienti|"
    "grazie|scuse|storie|parole|chiacchiere|cose|motivi|strade|mani|occhi"
)
# Sotto questa soglia un numero in lettere senza «monete» non è un prezzo: «facciamo due passi».
PREZZO_IN_LETTERE = 20


# Un numero in cifre o in lettere, fuori dalle graffe: con che parola continua dice se è un prezzo.
SOMMA = re.compile(
    r"\{[^{}]*\}|(?<!\w)(?:(?P<cifre>\d{1,3}(?:\.\d{3})+|\d+)|(?P<parola>[a-zé]{3,}))\b"
    r"(?P<monete>\s+monet[ae]\b)?(?=\s*(?P<dopo>\w*))",
    flags=re.I,
)


def in_lettere(numero: int) -> str:
    """Un numero da 1 a 9999 scritto in lettere, senza accenti: 328 è «trecentoventotto»."""
    if numero >= 1000:
        migliaia, resto = divmod(numero, 1000)
        return ("mille" if migliaia == 1 else f"{in_lettere(migliaia)}mila") + (
            in_lettere(resto) if resto else ""
        )
    if numero >= 100:
        centinaia, resto = divmod(numero, 100)
        return ("" if centinaia == 1 else UNITA[centinaia]) + "cento" + (in_lettere(resto) if resto else "")
    if numero >= 20:
        decina, unita = divmod(numero, 10)
        parola = DECINE[decina - 2]
        # «ventuno» e «ventotto» perdono la vocale della decina.
        return (parola[:-1] if unita in (1, 8) else parola) + UNITA[unita]
    return DA_DIECI[numero - 10] if numero >= 10 else UNITA[numero]


# Tutti i numeri che possono essere un prezzo: per leggerne uno basta cercarlo qui.
NUMERI = {in_lettere(numero): numero for numero in range(2, 10_000)}


def leggi_somma(trovato: re.Match) -> int | None:
    """Quante monete dice un numero trovato da SOMMA; None se non è un prezzo."""
    if trovato["cifre"]:
        return int(trovato["cifre"].replace(".", ""))
    if not trovato["parola"]:
        return None
    somma = NUMERI.get(trovato["parola"].lower().replace("é", "e"))
    dopo = (trovato["dopo"] or "").lower()
    da_solo = (somma or 0) >= PREZZO_IN_LETTERE and not re.fullmatch(NON_SONO_PREZZI, dopo)
    return somma if trovato["monete"] or da_solo else None


def somme_dette(testo: str) -> set[int]:
    """Tutte le somme scritte in un messaggio, in cifre o in lettere."""
    return {somma for trovato in SOMMA.finditer(testo) if (somma := leggi_somma(trovato)) is not None}
