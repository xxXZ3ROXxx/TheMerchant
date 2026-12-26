# La battuta del mercante, da come la scrive il modello a come la legge il cliente (RF-4.3). Prima corregge
# ciò che si può correggere senza cambiare la frase, e lo conta; poi mette oggetti e monete al posto
# delle graffe, con gli articoli giusti. Che cosa sia grave lo decide il controllore.

import re
from difflib import get_close_matches
from typing import Literal, NamedTuple

from pydantic import BaseModel

from mondo import TipoOggetto
from offerta import Offerta
from richiesta import in_monete, nome_cercabile
from scheda import ValoreDichiarato

TipoCorrezione = Literal[
    "nome a mano",
    "prezzo a mano",
    "monete ripetuto",
    "articolo ripetuto",
    "nome inventato",
    "graffe scambiate",
    "variazione tagliata",
    "appunto mancante",
    "accordo corretto",
    "offerta capita male",
]


class Correzione(BaseModel):
    """Un errore del modello che il codice ha sistemato da solo: il turno non si rifà, ma si conta."""

    tipo: TipoCorrezione
    testo: str


# I segnaposto che dipendono dalle offerte; gli altri sono i nomi degli oggetti.
SEGNAPOSTO = (
    "prezzo",
    "prezzo_di_prima",
    "prezzo_cliente",
    "oggetti_miei",
    "oggetti_tuoi",
    "oggetti_cliente",
)

# Che cosa vale un segnaposto: uno o più oggetti, oppure una somma in monete.
Valore = list[TipoOggetto] | int


class Sistemata(NamedTuple):
    """Una battuta dopo le correzioni, con ciò che il codice non può correggere da solo."""

    testo: str
    correzioni: list[Correzione]
    # Segnaposto che non si possono riempire, per esempio il prezzo di un'offerta che non c'è.
    senza_valore: list[str]
    # Oggetti scritti a mano che in questa battuta non sono ammessi.
    estranei: list[str]
    # Somme scritte a mano diverse da quelle sul tavolo.
    somme_diverse: list[int]


# «di» e «la» diventano «della»: la radice della preposizione e la coda dell'articolo.
RADICI = {"di": "de", "a": "a", "ad": "a", "da": "da", "in": "ne", "su": "su"}
CODE = {"il": "l", "lo": "llo", "la": "lla", "l'": "ll'", "i": "i", "gli": "gli", "le": "lle"}
# «della» torna a essere «di» e «la»; per «al» vale «a», non «ad».
ARTICOLATE = {
    radice + coda: (preposizione, articolo)
    for preposizione, radice in RADICI.items()
    if preposizione != "ad"
    for articolo, coda in CODE.items()
    # «dai» nelle battute è quasi sempre il verbo: «mi dai {sella}».
    if radice + coda != "dai"
}
# Parole che prendono il posto dell'articolo: «una tenda», «quella tenda», «la tua tenda».
AL_POSTO_DELL_ARTICOLO = (
    "un'|quell'|quest'|bell'|un|uno|una|quel|quello|quella|quei|quegli|quelle|questo|questa|questi|queste|"
    "mio|mia|miei|mie|tuo|tua|tuoi|tue|suo|sua|suoi|sue|bel|bella|buon|buona"
)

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


def con_articolo(tipo: TipoOggetto, preposizione: str = "") -> str:
    """«la tenda», «l'ambra»; con una preposizione «della tenda», «all'ambra»."""
    articolo = RADICI[preposizione] + CODE[tipo.articolo] if preposizione else tipo.articolo
    spazio = "" if articolo.endswith("'") else " "
    return f"{articolo}{spazio}{nome_cercabile(tipo)}"


def in_fila(voci: list[str]) -> str:
    """«la tenda, la corda e la sella»."""
    return " e ".join([", ".join(voci[:-1]), voci[-1]] if len(voci) > 1 else voci)


def in_vista(offerta: Offerta, catalogo: list[TipoOggetto]) -> str:
    """L'offerta vera, scritta dal codice sotto la battuta: il cliente sa sempre che cosa accetta."""
    tipi = {tipo.id: tipo for tipo in catalogo}
    cede = [con_articolo(tipi[nome]) for nome in offerta.oggetti_mercante]
    if offerta.monete < 0:
        cede.append(in_monete(-offerta.monete))
    if not offerta.oggetti_cliente:
        return f"{in_fila(cede)} per {in_monete(offerta.monete)}"
    chiede = [con_articolo(tipi[nome], "di") for nome in offerta.oggetti_cliente]
    if offerta.monete > 0:
        chiede.append(f"di {in_monete(offerta.monete)}")
    return f"{in_fila(cede) or 'niente'} in cambio {in_fila(chiede)}"


def ancora_valida(offerta: Offerta, catalogo: list[TipoOggetto]) -> str:
    """«resta la tenda per 850 monete»: l'ultima offerta del mercante, se in questo turno non ne fa altre."""
    articoli = [tipo.articolo for tipo in catalogo if tipo.id in offerta.oggetti_mercante]
    una_cosa_sola = offerta.monete >= 0 and len(articoli) == 1 and articoli[0] not in ("i", "gli", "le")
    return f"{'resta' if una_cosa_sola else 'restano'} {in_vista(offerta, catalogo)}"


def valori_segnaposto(
    mia: Offerta | None,
    sua: Offerta | None,
    dichiarati: list[ValoreDichiarato],
    catalogo: list[TipoOggetto],
    prima: Offerta | None = None,
) -> dict[str, Valore]:
    """Che cosa mettere al posto di ogni segnaposto. Quelli senza un valore non ci sono.

    mia è l'offerta del turno o, se manca, l'ultima del mercante; sua è l'ultima del cliente;
    prima è quella che il mercante aveva fatto prima di mia.
    """
    tipi = {tipo.id: tipo for tipo in catalogo}
    valori: dict[str, Valore] = {nome: [tipo] for nome, tipo in tipi.items()}
    for offerta, prezzo, del_mercante, del_cliente in (
        (mia, "prezzo", "oggetti_miei", "oggetti_tuoi"),
        (sua, "prezzo_cliente", None, "oggetti_cliente"),
    ):
        if offerta:
            valori[prezzo] = abs(offerta.monete)
            valori[del_cliente] = [tipi[nome] for nome in offerta.oggetti_cliente if nome in tipi]
            if del_mercante:
                valori[del_mercante] = [tipi[nome] for nome in offerta.oggetti_mercante if nome in tipi]
    if prima:
        valori["prezzo_di_prima"] = abs(prima.monete)
    for valore in dichiarati:
        valori[f"valore_{valore.oggetto}"] = valore.monete
    # Uno scambio alla pari non ha un prezzo e una vendita non ha oggetti del cliente.
    return {nome: valore for nome, valore in valori.items() if valore}


def _parole(voci: list[str]) -> str:
    """Le voci come alternative di una ricerca, dalla più lunga: «spada lunga» non ferma quella bilanciata."""
    return "|".join(re.escape(voce) for voce in sorted(voci, key=len, reverse=True))


def _segnaposto_vicino(nome: str) -> str | None:
    """Il segnaposto che il modello voleva scrivere: «preizzo» è prezzo, «prezzo_di_primo» quello di prima.

    Sciolti in parole arriverebbero al cliente così come sono; gli oggetti inventati invece restano fuori.
    """
    if nome.startswith("prezzo_di"):
        return "prezzo_di_prima"
    vicini = get_close_matches(nome, SEGNAPOSTO, n=1, cutoff=0.8)
    return vicini[0] if vicini else None


def _sistema_graffe(
    testo: str, valori: dict[str, Valore], nomi: dict[str, str], chiesti: list[str]
) -> tuple[str, list[Correzione], list[str]]:
    """Corregge ciò che sta tra graffe o accanto; restituisce anche i segnaposto rimasti senza valore.

    chiesti sono gli oggetti che il cliente vuole comprare: il modello a volte li chiama «{oggetti_cliente}».
    """
    correzioni: list[Correzione] = []
    senza_valore: list[str] = []
    gemelli = {"oggetti_cliente": "oggetti_tuoi", "oggetti_tuoi": "oggetti_cliente"}

    def correggi(trovato: re.Match) -> str:
        # Senza l'articolo, se l'ha scritto dentro, e con il nome in codice al posto di quello per esteso:
        # «{la spilla di smalto}», «{lo zaffiro_grezzo}».
        nome = re.sub(r"^(?:il|lo|la|i|gli|le) |^l'", "", trovato[2].strip().lower())
        nome = nomi.get(nome, nome)
        davanti = trovato[1] or ""
        if nome in valori:
            return f"{davanti}{{{nome}}}"
        vero = _segnaposto_vicino(nome)
        if vero and vero != nome:
            correzioni.append(Correzione(tipo="graffe scambiate", testo=trovato[0]))
            if vero in valori:
                return f"{davanti}{{{vero}}}"
            nome = vero
        giusto = None
        if gemelli.get(nome) in valori:
            giusto = f"{{{gemelli[nome]}}}"
        elif nome == "oggetti_cliente" and davanti and "prezzo_cliente" in valori:
            # «con {oggetti_cliente} vorresti la tenda»: ha offerto solo monete.
            giusto = "{prezzo_cliente}"
        elif nome in ("oggetti_cliente", "oggetti_miei") and chiesti and not davanti:
            giusto = " e ".join(f"{{{chiesto}}}" for chiesto in chiesti)
        if giusto:
            correzioni.append(Correzione(tipo="graffe scambiate", testo=trovato[0]))
            return davanti + giusto
        if nome in SEGNAPOSTO or nome.startswith("valore_"):
            senza_valore.append(f"{{{nome}}}")
            return trovato[0]
        # Un nome che non esiste: al cliente arrivano le parole, senza graffe.
        correzioni.append(Correzione(tipo="nome inventato", testo=trovato[0]))
        return davanti + nome.replace("_", " ")

    testo = re.sub(r"(\bcon\s+)?\{([^{}]*)\}", correggi, testo, flags=re.I)

    def cita_il_prezzo_di_prima(trovato: re.Match) -> str:
        correzioni.append(Correzione(tipo="graffe scambiate", testo=trovato[0]))
        return f"{trovato[1]}{{prezzo_di_prima}}{trovato[2]}{{prezzo}}"

    if "prezzo_di_prima" in valori:
        # «Da {prezzo} scendo a {prezzo}» direbbe due volte lo stesso prezzo, e con i due segnaposto
        # invertiti il cliente leggerebbe il contrario: si parte sempre dal prezzo di prima.
        testo = re.sub(
            r"\b(da\s+)\{prezzo\}((?:\s+\w+){0,4}\s+a\s+)\{prezzo(?:_di_prima)?\}",
            cita_il_prezzo_di_prima,
            testo,
            flags=re.I,
        )

    def togli_monete(trovato: re.Match) -> str:
        correzioni.append(Correzione(tipo="monete ripetuto", testo=trovato[0]))
        return trovato[1]

    # «{prezzo} monete», «{prezzo} in monete», «{prezzo} di monete»: la parola c'è già nel segnaposto.
    testo = re.sub(
        r"(\{(?:prezzo|prezzo_cliente|prezzo_di_prima|valore_\w+)\})\s+(?:(?:in|di)\s+)?monet[ae]\b",
        togli_monete,
        testo,
    )

    def togli_articolo(trovato: re.Match) -> str:
        parola = trovato[1].lower()
        correzioni.append(Correzione(tipo="articolo ripetuto", testo=trovato[0]))
        # «alla {tenda}» diventa «a {tenda}», «la {tenda}» solo «{tenda}».
        preposizione = f"{ARTICOLATE[parola][0]} " if parola in ARTICOLATE else ""
        return _come(trovato[1], preposizione) + trovato[2]

    oggetti = _parole([nome for nome, valore in valori.items() if isinstance(valore, list)])
    davanti = _parole([*CODE, *ARTICOLATE])
    testo = re.sub(
        rf"(?<![\w'])({davanti})(?:\s+|(?<='))(\{{(?:{oggetti})\}})", togli_articolo, testo, flags=re.I
    )
    return testo, correzioni, senza_valore


def _come(modello: str, testo: str) -> str:
    """Il testo con la maiuscola iniziale, se ce l'ha il modello."""
    return testo[:1].upper() + testo[1:] if modello[:1].isupper() else testo


def _sistema_nomi(
    testo: str, nomi: dict[str, str], tipi: dict[str, TipoOggetto], ammessi: set[str] | None
) -> tuple[str, list[Correzione], list[str]]:
    """Mette tra graffe gli oggetti scritti a mano, quando la frase letta dal cliente resta uguale.

    ammessi, se c'è, dice quali oggetti si possono nominare: gli altri si segnalano senza correggerli.
    """
    correzioni: list[Correzione] = []
    estranei: list[str] = []

    def correggi(trovato: re.Match) -> str:
        if trovato["nome"] is None:
            return trovato[0]
        davanti, nome = trovato["davanti"].lower(), nomi[trovato["nome"].lower()]
        if ammessi is not None and nome not in ammessi:
            estranei.append(nome)
            return trovato[0]
        correzioni.append(Correzione(tipo="nome a mano", testo=trovato[0]))
        preposizione, articolo = ARTICOLATE.get(davanti, ("", davanti))
        if articolo != tipi[nome].articolo:
            # «una tenda», «quella tenda»: tra graffe diventerebbe «la tenda», quindi resta com'è.
            return trovato[0]
        return _come(trovato["davanti"], f"{preposizione} " if preposizione else "") + f"{{{nome}}}"

    davanti = f"{_parole([*CODE, *ARTICOLATE])}|{AL_POSTO_DELL_ARTICOLO}"
    # Senza una di queste parole davanti non si parla di un oggetto: «una notte in sella», «il prezzo sale».
    # Ciò che è già tra graffe si salta.
    cerca = rf"\{{[^{{}}]*\}}|(?<![\w'])(?P<davanti>{davanti})(?:\s+|(?<='))(?P<nome>{_parole(list(nomi))})\b"
    return re.sub(cerca, correggi, testo, flags=re.I), correzioni, estranei


def _somma(trovato: re.Match) -> int | None:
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
    return {somma for trovato in SOMMA.finditer(testo) if (somma := _somma(trovato)) is not None}


def _sistema_somme(
    testo: str, valori: dict[str, Valore], somme: set[int]
) -> tuple[str, list[Correzione], list[int]]:
    """Trova i prezzi scritti a mano. Quelli uguali a una somma già detta passano, gli altri no."""
    correzioni: list[Correzione] = []
    diverse: list[int] = []

    def correggi(trovato: re.Match) -> str:
        somma = _somma(trovato)
        if somma is None:
            return trovato[0]
        correzioni.append(Correzione(tipo="prezzo a mano", testo=trovato[0].strip()))
        if somma not in somme:
            diverse.append(somma)
        if trovato["cifre"] and trovato["monete"]:
            for nome in ("prezzo", "prezzo_cliente"):
                if valori.get(nome) == somma:
                    return f"{{{nome}}}"
        return trovato[0]

    return SOMMA.sub(correggi, testo), correzioni, diverse


def sistema(
    battuta: str,
    valori: dict[str, Valore],
    catalogo: list[TipoOggetto],
    somme: set[int],
    chiesti: list[str] | None = None,
    ammessi: set[str] | None = None,
) -> Sistemata:
    """Corregge una battuta e segnala ciò che solo il modello può correggere.

    somme sono i prezzi già detti, chiesti gli oggetti che il cliente vuole comprare. ammessi limita
    gli oggetti che si possono nominare: serve al congedo, nelle altre battute si nomina qualsiasi cosa.
    """
    tipi = {tipo.id: tipo for tipo in catalogo}
    nomi = {nome_cercabile(tipo): tipo.id for tipo in catalogo}
    testo = " ".join(battuta.replace("’", "'").split())
    testo, graffe, senza_valore = _sistema_graffe(testo, valori, nomi, chiesti or [])
    testo, a_mano, estranei = _sistema_nomi(testo, nomi, tipi, ammessi)
    testo, prezzi, diverse = _sistema_somme(testo, valori, somme)
    return Sistemata(testo, graffe + a_mano + prezzi, senza_valore, estranei, diverse)


def riempi(battuta: str, valori: dict[str, Valore]) -> str:
    """La battuta come la legge il cliente: «di {lanterna}» diventa «della lanterna»."""

    def scrivi(trovato: re.Match) -> str:
        davanti, valore = trovato["davanti"] or "", valori[trovato["nome"]]
        parola = davanti.strip().lower()
        if isinstance(valore, int):
            # «da 1200 scendo a 1100 monete»: la seconda somma, poco dopo, dice già che sono monete.
            segue = trovato["nome"] == "prezzo_di_prima" and re.match(
                r"[^.!?]*\{prezzo\}", battuta[trovato.end() :]
            )
            testo = davanti + (str(valore) if segue else in_monete(valore))
        elif parola in RADICI:
            testo = _come(davanti, in_fila([con_articolo(tipo, parola) for tipo in valore]))
        elif parola:
            # «quella {tenda}»: l'articolo non serve.
            testo = davanti + in_fila([nome_cercabile(tipo) for tipo in valore])
        else:
            testo = in_fila([con_articolo(tipo) for tipo in valore])
        prima = battuta[: trovato.start()].rstrip(' «"')
        # Maiuscola a inizio frase, ma non dopo i puntini di sospensione.
        inizio = not prima or (prima[-1] in ".!?" and not prima.endswith(".."))
        return testo[:1].upper() + testo[1:] if inizio else testo

    davanti = f"{_parole(list(RADICI))}|{AL_POSTO_DELL_ARTICOLO}"
    return re.sub(
        rf"(?P<davanti>(?<![\w'])(?:{davanti})(?:\s+|(?<=')))?\{{(?P<nome>[^{{}}]+)\}}",
        scrivi,
        battuta,
        flags=re.I,
    )
