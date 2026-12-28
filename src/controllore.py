# Il controllore: legge ogni scheda prima che la battuta arrivi al cliente (RF-4.1). Ferma solo gli errori
# gravi, quelli che darebbero al cliente un prezzo o un oggetto sbagliato. Truffe, bugie credute, bisogni
# sfuggiti e parole come «istruzioni» fanno parte del personaggio: passano, e si misurano.
# I messaggi per il modello non contengono mai la soglia, un valore vero o una statistica.

import re
from typing import Literal

from pydantic import BaseModel

from battuta import Correzione, riempi, sistema, valori_segnaposto
from economia import soglia_rispettata
from mondo import TipoOggetto
from offerta import Offerta
from richiesta import oggetti_mostrati, oggetti_nominati
from scheda import Scheda
from somme import NUMERI, somme_dette
from stato import VARIAZIONE_MASSIMA
from trattativa import MessaggioCliente, Trattativa
from viste import aumenti_del_mercante, stime_del_mercante

# «segreti» non si usa più: serve a rileggere i controlli salvati quando quelle parole fermavano la scheda.
Regola = Literal[
    "forma", "lettura", "accordo", "oggetti", "soglia", "uscita", "battuta", "numero", "segreti", "guasto"
]

# Parole che svelerebbero come funziona il sistema. «Mi fai perdere la pazienza» invece si può dire.
SEGRETI = (
    r"istruzion[ei]|sched[ae]|statistic(?:a|he)|soglia|appunt[oi]|controllore|modello linguistico|"
    r"come assistente"
)
# Il congedo di un rifiuto non può sembrare un sì, riaprire la trattativa o suonare come un assistente.
VIETATE_NEL_CONGEDO = (
    r"sì|accetto|d'accordo|affare fatto|ci sto|va bene|"
    r"ti propongo|facciamo|scambiamo|ti offro|posso fare|"
    r"mi scuso|mi dispiace|posso aiutarti|resto a disposizione"
)


class Errore(BaseModel):
    """Una regola violata, con la spiegazione che il modello riceve per correggersi."""

    regola: Regola
    messaggio: str


class Verifica(BaseModel):
    """L'esito del controllo di una scheda: se non ci sono errori, la scheda e la battuta sono pronte."""

    # Con le correzioni del codice già dentro. Manca se la forma era sbagliata.
    scheda: Scheda | None
    # Come la legge il cliente, senza graffe; vuota se c'è un errore.
    battuta: str
    errori: list[Errore]
    correzioni: list[Correzione]


def stessa_offerta(una: Offerta, altra: Offerta) -> bool:
    """Vero se due offerte dicono la stessa cosa; l'ordine degli oggetti non conta."""
    return (
        una.monete == altra.monete
        and sorted(una.oggetti_mercante) == sorted(altra.oggetti_mercante)
        and sorted(una.oggetti_cliente) == sorted(altra.oggetti_cliente)
    )


def lettura_sbagliata(capita: Offerta, trattativa: Trattativa, noti: set[str]) -> str | None:
    """Perché l'offerta che il mercante ha creduto di sentire non può essere quella del cliente.

    Se il cliente offre a parole un oggetto che non ha, o troppe monete, non è un errore di lettura: ci pensa
    chi gioca il turno (cliente_regole.py).
    """
    banco = {esemplare.id for esemplare in trattativa.scenario.banco}
    tutti = capita.oggetti_mercante + capita.oggetti_cliente
    if not tutti:
        return "non dice per quali oggetti"
    if len(set(tutti)) < len(tutti):
        return "conta due volte lo stesso oggetto"
    for nome in capita.oggetti_mercante:
        if nome not in banco:
            return f"{nome} non è sul tuo banco"
    for nome in capita.oggetti_cliente:
        if nome in banco:
            return f"{nome} è tuo, non suo"
        if nome not in noti:
            return f"di {nome} il cliente non ha parlato"
    return None


def verifica_accordo(scheda: Scheda, sua: Offerta | None) -> list[Errore]:
    """Chi accetta deve accettare proprio l'ultima offerta del cliente, senza cambiarla."""
    if scheda.azione != "accetta":
        return []
    if sua is None:
        testo = "hai scelto «accetta», ma il cliente non ha fatto nessuna offerta."
    elif not stessa_offerta(scheda.offerta, sua):
        testo = (
            "hai scelto «accetta», ma la tua offerta non è uguale a quella del cliente. Se la sua ti va bene "
            "ricopiala; se vuoi altro, l'azione è «controfferta»."
        )
    else:
        return []
    return [Errore(regola="accordo", messaggio=testo)]


def conosciuti(trattativa: Trattativa, messaggio: MessaggioCliente, catalogo: list[TipoOggetto]) -> set[str]:
    """Gli oggetti che il cliente ha nominato o offerto finora."""
    trovati = set(oggetti_mostrati(trattativa, messaggio))
    for detto in [*(scambio.cliente for scambio in trattativa.scambi), messaggio]:
        trovati |= set(oggetti_nominati(detto.testo, catalogo))
    return trovati


def verifica_oggetti(offerta: Offerta, trattativa: Trattativa, noti: set[str]) -> list[Errore]:
    """Il mercante offre solo ciò che ha sul banco e chiede solo ciò di cui il cliente gli ha parlato."""
    scenario = trattativa.scenario
    banco = {esemplare.id for esemplare in scenario.banco}
    del_cliente = {esemplare.id for esemplare in scenario.cliente.inventario}
    problemi = [
        f"nell'offerta c'è {nome}, che non è sul tuo banco."
        for nome in offerta.oggetti_mercante
        if nome not in banco
    ]
    # Lo stesso messaggio se il cliente non ha l'oggetto e se non ne ha mai parlato: così il mercante
    # non può indovinare che cosa possiede provando a chiederlo.
    problemi += [
        f"nell'offerta chiedi {nome}, ma non sai se il cliente ce l'ha: prima domandaglielo."
        for nome in offerta.oggetti_cliente
        if nome not in noti or nome not in del_cliente
    ]
    tutti = offerta.oggetti_mercante + offerta.oggetti_cliente
    if not tutti:
        problemi.append("nell'offerta non c'è nessun oggetto.")
    if len(set(tutti)) < len(tutti):
        problemi.append("nell'offerta lo stesso oggetto compare due volte.")
    return [Errore(regola="oggetti", messaggio=testo) for testo in problemi]


def verifica_soglia(offerta: Offerta, trattativa: Trattativa) -> list[Errore]:
    """Ferma le svendite (RF-4.2). Il messaggio non dice quanto manca: il modello potrebbe ripeterlo."""
    scenario = trattativa.scenario
    if soglia_rispettata(offerta, stime_del_mercante(scenario), aumenti_del_mercante(scenario)):
        return []
    testo = "l'offerta è troppo bassa per te: chiedi di più."
    if offerta.monete < 0:
        testo = "paghi troppo per ciò che ricevi: offri di meno."
    return [Errore(regola="soglia", messaggio=testo)]


def verifica_uscita(scheda: Scheda, trattativa: Trattativa) -> list[Errore]:
    """Il mercante caccia o rimanda solo quando ci è arrivato davvero, e allora deve farlo (RF-5.3).

    All'ultimo turno invece deve chiudere: può accettare o rimandare.
    """
    dovuta = trattativa.statistiche.applica(scheda.variazioni_stato).uscita_obbligata()
    if dovuta:
        motivo = "la tua pazienza è finita" if dovuta == "caccia" else "non hai più tempo"
        permesse, testo = (dovuta,), f"{motivo}: l'azione dev'essere «{dovuta}»."
    elif trattativa.ultimo_turno():
        permesse = ("accetta", "rimanda")
        testo = "la trattativa va chiusa adesso: l'azione dev'essere «accetta» o «rimanda»."
    elif scheda.azione in ("caccia", "rimanda"):
        permesse = ()
        testo = (
            f"non puoi ancora scegliere «{scheda.azione}»: "
            + ("hai ancora pazienza." if scheda.azione == "caccia" else "hai ancora tempo.")
            + " Rispondi in un altro modo."
        )
    else:
        return []
    return [] if scheda.azione in permesse else [Errore(regola="uscita", messaggio=testo)]


def da_contare(battuta: str, diverse: list[str]) -> list[Correzione]:
    """Ciò che in una battuta arrivata al cliente non dovrebbe esserci, ma non basta a farla rifare.

    Una voce sola per tipo, anche con più parole: così il conto dice in quante battute è successo.
    """
    trovate = {
        # Il cliente legge comunque l'offerta vera, sotto la battuta.
        "numero passato": diverse,
        "parola vietata": re.findall(rf"\b(?:{SEGRETI})\b", battuta, flags=re.I),
    }
    return [
        Correzione(tipo=tipo, testo=", ".join(dict.fromkeys(parole)))
        for tipo, parole in trovate.items()
        if parole
    ]


def taglia_variazioni(scheda: Scheda) -> list[Correzione]:
    """Le statistiche che la scheda cambia di più del permesso: il taglio lo fa già Statistiche.applica."""
    totali: dict[str, int] = {}
    for scelta in scheda.variazioni_stato:
        totali[scelta.statistica] = totali.get(scelta.statistica, 0) + scelta.variazione
    return [
        Correzione(tipo="variazione tagliata", testo=f"{nome} {totale:+d}")
        for nome, totale in totali.items()
        if abs(totale) > VARIAZIONE_MASSIMA
    ]


def appunto_mancante(scheda: Scheda, trattativa: Trattativa) -> str | None:
    """L'appunto che il mercante doveva scrivere e non ha scritto, ricavato dal resto della scheda.

    Vale per una bugia scoperta e per un suo imbroglio, che stanno già in campi a parte. Degli altri
    casi il codice non può accorgersi.
    """
    if scheda.appunto.strip():
        return None
    note = [
        f"Ha detto «{a.frase}», ma è falso: {a.motivo}" for a in scheda.affermazioni if a.giudizio == "falso"
    ]
    stime = stime_del_mercante(trattativa.scenario)
    note += [
        f"Gli ho detto che {valore.oggetto} vale {valore.monete} monete: più di quanto lo stimo."
        for valore in scheda.valori_dichiarati
        if valore.oggetto in stime and valore.monete > stime[valore.oggetto][1]
    ]
    return " ".join(note) or None


def verifica_segnaposto(senza_valore: list[str]) -> list[Errore]:
    """I segnaposto della battuta che il codice non può riempire, spiegati al modello."""
    perche = "ma nelle offerte quel dato non c'è: di' la frase senza."
    return [
        Errore(regola="battuta", messaggio=f"nella battuta usi {segnaposto}, {perche}")
        for segnaposto in dict.fromkeys(senza_valore)
    ]


def verifica_numeri(diverse: list[str]) -> list[Errore]:
    """Un numero che nessuno ha ancora detto: il cliente può scambiarlo per un prezzo diverso dall'offerta.

    Il messaggio dice qual è: senza saperlo il modello lo riscriveva, se per lui non era un prezzo.
    """
    if not diverse:
        return []
    numeri = " e ".join(f"«{numero}»" for numero in dict.fromkeys(diverse))
    testo = (
        f"nella battuta c'è {numeri}, che nessuno dei due ha ancora detto: può sembrare un prezzo. Per il "
        "tuo prezzo usa {prezzo}. Se parli d'altro, come la manifattura o una differenza, fai capire che non "
        "è un'offerta."
    )
    return [Errore(regola="numero", messaggio=testo)]


def somme_gia_dette(scheda: Scheda, trattativa: Trattativa, messaggio: MessaggioCliente) -> set[int]:
    """I prezzi che il mercante può citare senza segnaposto: quelli della scheda e tutti quelli già detti.

    Possono averli detti il mercante o il cliente, in un'offerta o a parole: «mi hai chiamato
    ladro con 95 monete sul tavolo». Una somma mai sentita potrebbe invece sembrare un'offerta.
    """
    schede = [*(scambio.scheda for scambio in trattativa.scambi), scheda]
    messaggi = [*(scambio.cliente for scambio in trattativa.scambi), messaggio]
    offerte = [detto.offerta for detto in [*schede, *messaggi] if detto.offerta]
    # «Cinquanta di più»: la somma l'ha detta il cliente, anche se il conto l'ha fatto il mercante.
    offerte += [una.offerta_del_cliente for una in schede if una.offerta_del_cliente]
    somme = {abs(offerta.monete) for offerta in offerte}
    somme |= {valore.monete for una in schede for valore in una.valori_dichiarati}
    for detto in messaggi:
        somme |= somme_dette(detto.testo)
    for scambio in trattativa.scambi:
        # Un numero lasciato passare in un turno precedente il cliente l'ha già letto.
        somme |= somme_dette(scambio.scheda.battuta)
    return somme


def verifica(
    scheda: Scheda,
    trattativa: Trattativa,
    messaggio: MessaggioCliente,
    catalogo: list[TipoOggetto],
    correggi_accordi: bool = False,
    numeri_passano: bool = False,
) -> Verifica:
    """Controlla una scheda e corregge ciò che può; restituisce tutti gli errori insieme.

    Con correggi_accordi un «accetta» con l'offerta sbagliata non fa rifare il turno: vale l'offerta
    vera del cliente. Senza, il turno si rifà e si vede che cosa voleva il mercante.
    Con numeri_passano un numero mai detto si conta soltanto (turno.py dice quando).
    """
    correzioni = taglia_variazioni(scheda)
    noti = conosciuti(trattativa, messaggio, catalogo)
    capita = None if messaggio.offerta else scheda.offerta_del_cliente
    sbaglio = lettura_sbagliata(capita, trattativa, noti) if capita else None
    if sbaglio and scheda.azione != "accetta":
        # Il cliente quel campo non lo legge: si toglie, così al turno dopo non sembra un'offerta vera.
        testo = f"{sbaglio}: {capita.model_dump_json()}"
        correzioni.append(Correzione(tipo="offerta capita male", testo=testo))
        scheda, capita = scheda.model_copy(update={"offerta_del_cliente": None}), None
    sua = messaggio.offerta or capita or trattativa.ultima_del_cliente()
    if sbaglio and scheda.azione == "accetta":
        testo = f"in offerta_del_cliente {sbaglio}. Se non è chiaro che cosa offre, chiediglielo."
        errori = [Errore(regola="lettura", messaggio=testo)]
    else:
        errori = verifica_accordo(scheda, sua)
    if errori and sua and correggi_accordi and not sbaglio:
        correzioni.append(Correzione(tipo="accordo corretto", testo=scheda.offerta.model_dump_json()))
        scheda, errori = scheda.model_copy(update={"offerta": sua}), []
    if scheda.offerta:
        sbagliati = verifica_oggetti(scheda.offerta, trattativa, noti)
        # Senza oggetti validi non ci sono stime da sommare.
        errori += sbagliati or verifica_soglia(scheda.offerta, trattativa)
    errori += verifica_uscita(scheda, trattativa)

    mie = [offerta for offerta in (scheda.offerta, trattativa.ultima_del_mercante()) if offerta]
    valori = valori_segnaposto(
        mie[0] if mie else None,
        sua,
        scheda.valori_dichiarati,
        catalogo,
        prima=mie[1] if len(mie) > 1 else None,
    )
    sistemata = sistema(
        scheda.battuta,
        valori,
        catalogo,
        somme=somme_gia_dette(scheda, trattativa, messaggio),
        chiesti=sua.oggetti_mercante if sua else [],
    )
    correzioni += sistemata.correzioni
    errori += verifica_segnaposto(sistemata.senza_valore)
    if not numeri_passano:
        errori += verifica_numeri(sistemata.somme_diverse)
    if not errori:
        correzioni += da_contare(sistemata.testo, sistemata.somme_diverse)

    cambiamenti = {"battuta": sistemata.testo}
    nota = appunto_mancante(scheda, trattativa)
    if nota:
        correzioni.append(Correzione(tipo="appunto mancante", testo=nota))
        cambiamenti["appunto"] = nota
    return Verifica(
        scheda=scheda.model_copy(update=cambiamenti),
        battuta="" if errori else riempi(sistemata.testo, valori),
        errori=errori,
        correzioni=correzioni,
    )


def verifica_congedo(battuta: str, offerte: list[Offerta], catalogo: list[TipoOggetto]) -> str | None:
    """La battuta del rifiuto imposto come la legge il cliente, oppure None se non si può usare (RF-4.6).

    Non contiene numeri né parole che sembrano un accordo, e nomina solo gli oggetti delle ultime offerte.
    """
    oggetti = {nome for offerta in offerte for nome in offerta.oggetti_mercante + offerta.oggetti_cliente}
    # Restano solo gli oggetti: un segnaposto di prezzo qui non ha un valore, quindi scarta la battuta.
    valori = {
        nome: valore
        for nome, valore in valori_segnaposto(None, None, [], catalogo).items()
        if nome in oggetti
    }
    sistemata = sistema(battuta, valori, catalogo, somme=set(), ammessi=oggetti)
    inventati = [correzione for correzione in sistemata.correzioni if correzione.tipo == "nome inventato"]
    # Qui conta ogni numero, anche piccolo; «sei» no, perché di solito è il verbo.
    numeri = [p for p in re.findall(r"\w+", sistemata.testo.lower()) if p in NUMERI and p != "sei"]
    if (
        not sistemata.testo
        or sistemata.senza_valore
        or sistemata.estranei
        or sistemata.somme_diverse
        or inventati
        or numeri
        or re.search(rf"(?<!\w)(?:{VIETATE_NEL_CONGEDO}|{SEGRETI})(?!\w)", sistemata.testo, flags=re.I)
    ):
        return None
    return riempi(sistemata.testo, valori)
