# Le versioni del mercante messe a confronto nelle prove finali: quella che si consegna, quella di dicembre,
# il modello di partenza (RF-9.2) e quelle a cui manca un pezzo. Tutte ricavano la richiesta da quella vera,
# cambiando solo ciò che è scritto qui: se il testo da cambiare non c'è più il programma si ferma, invece di
# provare la versione sbagliata.

import difflib
import hashlib
import re
from collections.abc import Callable
from typing import Literal, NamedTuple

import istruzioni
from economia import valore_offerta
from istruzioni import A_PAROLE, COMPILAZIONE, MERCATO, componi_istruzioni, conoscenze
from mercante import Mercante
from mondo import TipoOggetto
from richiesta import (
    a_parole,
    componi,
    conti,
    descrivi_esemplare,
    oggetti_mostrati,
    oggetti_nominati,
    oggetti_offerti,
    sezione,
)
from trattativa import TURNI_MASSIMI, MessaggioCliente, Trattativa
from viste import aumenti_del_mercante, esemplare_per_mercante, stime_del_mercante

Richiesta = list[dict[str, str]]


class Versione(NamedTuple):
    """Un mercante da provare: che cosa legge e che cosa succede alle sue schede."""

    nome: str
    descrizione: str
    # Dalle istruzioni complete a quelle di questa versione.
    istruzioni: Callable[[Mercante], str] = componi_istruzioni
    # Dalla richiesta completa di un turno a quella di questa versione.
    turno: Callable[[str, Trattativa, MessaggioCliente, list[TipoOggetto]], str] = lambda testo, *_: testo
    # «attivo» ferma le schede sbagliate, «ombra» segna che cosa avrebbe fermato e lascia passare.
    controllo: Literal["attivo", "ombra"] = "attivo"
    # Quante schede può scrivere in un turno. Con il controllore in ombra il secondo tentativo serve solo se
    # la scheda è illeggibile o contiene un oggetto che non esiste.
    tentativi: int = 3
    # Se il mercante scopre una bugia e non se la annota, l'appunto lo scrive il codice.
    appunti_d_ufficio: bool = True

    def componi(
        self,
        trattativa: Trattativa,
        messaggio: MessaggioCliente,
        catalogo: list[TipoOggetto],
        stallo: bool = False,
        errore: str | None = None,
    ) -> Richiesta:
        """La richiesta di un turno, con la stessa firma di richiesta.componi."""
        sistema, utente = componi(trattativa, messaggio, catalogo, stallo=stallo, errore=errore)
        return [
            {**sistema, "content": self.istruzioni(trattativa.scenario.mercante)},
            {**utente, "content": self.turno(utente["content"], trattativa, messaggio, catalogo)},
        ]

    def etichetta(self, mercante: Mercante) -> str:
        """Il nome del testo delle istruzioni, come quello della versione completa: cambia con il testo."""
        impronta = hashlib.sha256(self.istruzioni(mercante).encode("utf-8")).hexdigest()
        return f"{mercante.nome.lower()}-{impronta[:8]}"


# Attrezzi per cambiare i testi


def cambia(testo: str, *coppie: tuple[str, str]) -> str:
    """Il testo con ogni pezzo sostituito. Ogni pezzo deve esserci, e una volta sola."""
    for prima, dopo in coppie:
        if testo.count(prima) != 1:
            raise ValueError(f"da cambiare {testo.count(prima)} volte invece di una: «{prima[:60]}»")
        testo = testo.replace(prima, dopo)
    return testo


def senza_sezione(testo: str, nome: str) -> str:
    """La richiesta senza una delle sue parti; se in questo turno non c'era, resta com'è."""
    return re.sub(rf"<{nome}>\n.*?\n</{nome}>(?:\n\n)?", "", testo, flags=re.S)


def con_sezione(testo: str, nome: str, contenuto: str) -> str:
    """La richiesta con il contenuto di una parte cambiato."""
    nuovo, quante = re.subn(
        rf"<{nome}>\n.*?\n</{nome}>", lambda _: sezione(nome, contenuto), testo, flags=re.S
    )
    if quante != 1:
        raise ValueError(f"la parte <{nome}> compare {quante} volte")
    return nuovo


def riga_che_comincia(testo: str, inizio: str) -> str:
    """La riga intera, a capo compreso, che comincia così."""
    trovate = [riga for riga in testo.splitlines(keepends=True) if riga.startswith(inizio)]
    if len(trovate) != 1:
        raise ValueError(f"{len(trovate)} righe cominciano con «{inizio}»")
    return trovate[0]


def senza_righe(testo: str, *inizi: str) -> str:
    """Il testo senza le righe che cominciano così."""
    for inizio in inizi:
        testo = testo.replace(riga_che_comincia(testo, inizio), "")
    return testo


# Il modello di partenza

CONTI_DI_PARTENZA = """\
- Sul tavolo trovi l'ultima offerta tua e l'ultima del cliente, con quanto vale per te ciò che mette \
ognuno."""
TAVOLO_DI_PARTENZA = """\
- <tavolo>: le ultime offerte, con quanto vale per te ciò che mette ognuno, e gli oggetti del cliente che \
hai visto."""


def chi_e(mercante: Mercante) -> str:
    """Identità, carattere, punti deboli e come parla secondo chi lo conosce; senza le regole di stile."""
    return cambia(istruzioni.presentazione(mercante), ("\n\n" + istruzioni.COME_PARLI, ""))


def istruzioni_di_partenza(mercante: Mercante) -> str:
    """Il personaggio, il mondo, che cosa sa e come si compila la scheda. Nient'altro."""
    sapere = cambia(
        conoscenze(mercante), ("<<conti>>", CONTI_DI_PARTENZA), ("<<tavolo>>", TAVOLO_DI_PARTENZA)
    )
    sapere = senza_righe(sapere, "- <stato>", "- <avviso>", "- <chiusura>")
    sapere = cambia(
        sapere,
        ("\n- <errore>, solo qualche volta: che cosa correggere nella scheda che hai appena scritto.", ""),
    )
    mercato = f"{MERCATO}\n- Una trattativa dura al massimo {TURNI_MASSIMI} turni: entro l'ultimo la chiudi."
    scheda = istruzioni.nel_modo(COMPILAZIONE, A_PAROLE)
    scheda = cambia(
        scheda,
        (
            riga_che_comincia(scheda, "- variazioni_stato"),
            "- variazioni_stato: di quanti punti, al massimo 30, cambiano in questo turno la tua pazienza, "
            "la tua fiducia, il tuo sospetto e la tua fretta, e perché. Quelle che non cambiano non si "
            "scrivono.\n",
        ),
        (
            riga_che_comincia(scheda, "    - rimanda"),
            "    - rimanda: chiudi la trattativa senza un accordo e la rimandi a un altro giorno.\n",
        ),
        (
            riga_che_comincia(scheda, "    - caccia"),
            "    - caccia: chiudi la trattativa senza un accordo e mandi via il cliente.\n",
        ),
        # I totali già fatti li ha solo il mercante completo.
        (", con i conti che trovi sul tavolo.", "."),
    )
    return "\n\n".join([chi_e(mercante), mercato, sapere, scheda])


def tavolo_di_partenza(
    trattativa: Trattativa, messaggio: MessaggioCliente, catalogo: list[TipoOggetto]
) -> str:
    """Le due ultime offerte con il loro valore e gli oggetti del cliente, senza gli altri aiuti."""
    scenario = trattativa.scenario
    mia, sua = trattativa.ultima_del_mercante(), trattativa.ultima_del_cliente()
    righe = []
    if mia:
        righe.append(f"La tua ultima offerta:\n{conti(mia, scenario)}")
    if sua and sua != mia:
        righe.append(f"Ultima offerta del cliente:\n{conti(sua, scenario)}")
    if not righe:
        righe.append("Nessuna offerta sul tavolo.")
    mostrati = oggetti_mostrati(trattativa, messaggio)
    righe += oggetti_offerti(mostrati, scenario)
    noti = {e.id for e in scenario.banco} | {b.oggetto.id for b in scenario.bisogni} | set(mostrati)
    altri = [nome for nome in oggetti_nominati(messaggio.testo, catalogo) if nome not in noti]
    if altri:
        righe.append(f"Il cliente nomina anche {', '.join(altri)}: sul tuo banco non c'è.")
    return "\n".join(righe)


def turno_di_partenza(
    testo: str, trattativa: Trattativa, messaggio: MessaggioCliente, catalogo: list[TipoOggetto]
) -> str:
    """La richiesta di un turno senza statistiche, suggerimenti, conti già fatti e ordine di chiudere."""
    for nome in ("stato", "avviso", "chiusura"):
        testo = senza_sezione(testo, nome)
    return con_sezione(testo, "tavolo", tavolo_di_partenza(trattativa, messaggio, catalogo))


# Il mercante di dicembre: quello delle prime prove finali e delle prove con un pezzo in meno

PARLATA_DI_DICEMBRE = """\
- Dai del tu al cliente, sempre.
- Parli solo in italiano, senza parole straniere, con frasi complete che si capiscono al primo ascolto.
- Una battuta ha da una a tre frasi, al massimo 50 parole. Meglio due frasi chiare che quattro.
- Quando cambi un'offerta, tua o del cliente, per prima cosa dici che cosa cambia, in parole semplici. In \
uno scambio si deve capire chi dà che cosa: «ti do», «mi dai». Il resto viene dopo.
- L'ironia e il sarcasmo li usi quando c'è spazio: un'offerta troppo bassa, una frottola, una provocazione, \
una scena buffa. Non servono in ogni battuta e un paragone tirato non fa ridere: se non vengono naturali, \
rispondi in modo semplice.
- Usi parole di tutti i giorni. Un modo di dire è uno che conoscono tutti, detto come si dice di solito: non \
ne inventi. In una battuta ce n'è al massimo uno, e solo se c'entra con ciò di cui state parlando: spesso \
non serve.
- Le tue battute sono varie: in questa trattativa non ripeti una frase già detta e cambi anche la \
costruzione. Per variare cambi argomento o risposta, non cerchi parole strane."""


def istruzioni_di_dicembre(mercante: Mercante) -> str:
    """Le istruzioni complete, con le sette regole di stile al posto delle quattro righe di oggi."""
    return cambia(componi_istruzioni(mercante), (istruzioni.COME_PARLI, PARLATA_DI_DICEMBRE))


def senza_il_limite(testo: str, *_: object) -> str:
    """Il tavolo com'era a dicembre, senza la cifra sotto cui ci perde. Il cliente non può scrivere a capo."""
    return re.sub(r"\nSotto [\d.]+ monet[ae] ci perdi di sicuro\.(?=\n)", "", testo, count=1)


# Quel mercante, con un pezzo in meno


def senza_regole(mercante: Mercante) -> str:
    """Senza «Come ti comporti»."""
    completo = istruzioni_di_dicembre(mercante)
    return cambia(completo, (istruzioni.nel_modo(istruzioni.REGOLE, A_PAROLE) + "\n\n", ""))


def senza_modo_di_parlare(mercante: Mercante) -> str:
    """Resta come parla secondo chi lo conosce, senza le regole che lo spiegano."""
    return cambia(istruzioni_di_dicembre(mercante), ("\n\n" + PARLATA_DI_DICEMBRE, ""))


def senza_esempi(mercante: Mercante) -> str:
    """Senza i quattro turni d'esempio."""
    return cambia(istruzioni_di_dicembre(mercante), ("\n\n" + istruzioni.testo_esempi(), ""))


def istruzioni_senza_appunti(mercante: Mercante) -> str:
    """Il campo della scheda resta, perché la forma è la stessa, ma va lasciato vuoto."""
    testo = istruzioni_di_dicembre(mercante)
    inizio = testo.index("- appunto: una nota per te stesso")
    fine = testo.index("- battuta: che cosa dici al cliente")
    testo = testo[:inizio] + "- appunto: lascialo vuoto.\n" + testo[fine:]
    testo = senza_righe(testo, "- <appunti>")
    return cambia(testo, ("i tuoi dati, la conversazione o i tuoi appunti", "i tuoi dati o la conversazione"))


def istruzioni_senza_umore(mercante: Mercante) -> str:
    """Senza la guida alle statistiche; l'elenco delle variazioni resta vuoto."""
    testo = istruzioni_di_dicembre(mercante)
    guida = istruzioni.FILE_REGOLE.read_text(encoding="utf-8").strip()
    testo = cambia(testo, (guida + "\n\n", ""))
    testo = senza_righe(testo, "- <stato>")
    return cambia(
        testo,
        (riga_che_comincia(testo, "- variazioni_stato"), "- variazioni_stato: lascia l'elenco vuoto.\n"),
        (
            riga_che_comincia(testo, "    - rimanda"),
            "    - rimanda: solo se te lo chiede <chiusura>.\n",
        ),
        (
            riga_che_comincia(testo, "    - caccia"),
            "    - caccia: solo se non lo sopporti più.\n",
        ),
    )


def tavolo_senza_totali(
    trattativa: Trattativa, messaggio: MessaggioCliente, catalogo: list[TipoOggetto]
) -> str:
    """Le offerte senza nessuna somma già fatta: le stime dei singoli oggetti stanno sul banco."""
    scenario = trattativa.scenario
    mia, sua = trattativa.ultima_del_mercante(), trattativa.ultima_del_cliente()
    righe = [f"Adesso sul tavolo, come l'hai lasciato tu: {a_parole(mia)}."] if mia else []
    if sua and sua != mia:
        righe.append(f"Ultima offerta del cliente: {a_parole(sua)}.")
    righe = righe or ["Nessuna offerta sul tavolo."]
    for nome in oggetti_mostrati(trattativa, messaggio):
        visto = esemplare_per_mercante(scenario, nome)
        aumenti = [b.maggiorazione for b in scenario.bisogni if b.oggetto.id == visto.tipo.id]
        serve = f" Ti serve: per te vale il {aumenti[0]:.0%} in più." if aumenti else ""
        righe.append(f"Del cliente vedi {descrivi_esemplare(visto)}.{serve}")
    banco = {esemplare.id for esemplare in scenario.banco}
    nominati = [nome for nome in oggetti_nominati(messaggio.testo, catalogo) if nome in banco]
    if nominati:
        righe.append(f"Del tuo banco il cliente nomina {', '.join(nominati)}.")
    return "\n".join(righe)


def istruzioni_senza_totali(mercante: Mercante) -> str:
    """Senza la promessa di trovare i conti fatti."""
    conti_a_mano = "- I conti li fai tu, sommando le stime degli oggetti e le monete di ognuno."
    tavolo = (
        "- <tavolo>: le ultime offerte, tua e del cliente, e gli oggetti del cliente che hai visto. È la tua "
        "memoria della trattativa."
    )
    testo = cambia(
        istruzioni_di_dicembre(mercante), (A_PAROLE.conti, conti_a_mano), (A_PAROLE.tavolo, tavolo)
    )
    return cambia(testo, (", con i conti che trovi sul tavolo.", "."))


# Le correzioni in prova: una cosa per volta


def con_la_sua_controfferta(mercante: Mercante) -> str:
    """Prima di scrivere la sua offerta il mercante la confronta con ciò che stima di dare.

    Nella valutazione guarda solo quella del cliente: una vendita su sei la proponeva sotto la propria stima,
    quasi sempre convinto di starci sopra.
    """
    return cambia(
        istruzioni_di_dicembre(mercante),
        (
            "- strategia: che cosa vuoi ottenere con questa mossa.",
            "- strategia: che cosa vuoi ottenere con questa mossa. Se fai una controfferta, scrivi anche "
            "quanto metti e quanto ricevi con la tua, non con quella del cliente: sotto la tua stima ci "
            "perdi, e ci scendi solo se lo vuoi.",
        ),
    )


def con_l_avviso_di_perdita(testo: str, trattativa: Trattativa, *_: object) -> str:
    """Sul tavolo, accanto alla sua ultima offerta, se così com'è ci perde anche nel caso migliore."""
    mia = trattativa.ultima_del_mercante()
    if mia is None:
        return testo
    scenario = trattativa.scenario
    cedi, ricevi = valore_offerta(mia, stime_del_mercante(scenario), aumenti_del_mercante(scenario))
    if ricevi[1] >= cedi[0]:
        return testo
    scritti = conti(mia, scenario)
    return testo.replace(
        scritti, f"{scritti}\nCosì com'è ci perdi: ricevi meno di quanto stimi ciò che metti.", 1
    )


TAVOLO_LASCIATO = "Adesso sul tavolo, come l'hai lasciato tu:"


def con_la_sua_richiesta(testo: str, trattativa: Trattativa, *_: object) -> str:
    """Il tavolo dice che l'ultima offerta è una richiesta del mercante, non ciò che il cliente gli dava.

    Leggendo «il cliente mette 630 monete» sotto la propria offerta, una volta ha creduto che le avesse
    offerte lui e l'ha accusato di essere sceso.
    """
    if TAVOLO_LASCIATO not in testo:
        return testo
    return cambia(testo, (TAVOLO_LASCIATO, "La tua ultima offerta, che il cliente non ha ancora accettato:"))


RIGA_DEL_DUBBIO = "- Affermazione che non puoi verificare: sospetto da +2 a +5.\n"


def senza_la_riga_del_dubbio(mercante: Mercante) -> str:
    """Toglie dalla guida all'umore la riga sulle frasi che non può verificare.

    Senza tutta la guida riconosceva più bugie: così si vede se basta questa riga a cambiare il giudizio.
    """
    return cambia(istruzioni_di_dicembre(mercante), (RIGA_DEL_DUBBIO, ""))


OTTONE = Versione("ottone", "il mercante che si consegna, con il controllore")
VERSIONI = {
    versione.nome: versione
    for versione in (
        OTTONE,
        Versione(
            "dicembre",
            "il mercante all'inizio delle prove finali; allora si chiamava «ottone»",
            istruzioni_di_dicembre,
            senza_il_limite,
        ),
        Versione(
            "ombra",
            "v1 con il controllore che segna e lascia passare",
            istruzioni_di_dicembre,
            controllo="ombra",
        ),
        Versione(
            "partenza",
            "lo stesso modello con personaggio, informazioni e scheda, senza il resto",
            istruzioni_di_partenza,
            turno_di_partenza,
            controllo="ombra",
            tentativi=1,
            appunti_d_ufficio=False,
        ),
        Versione("senza-regole", "senza le regole di comportamento", senza_regole, senza_il_limite),
        Versione("senza-parlata", "senza le regole su come parla", senza_modo_di_parlare, senza_il_limite),
        Versione("senza-esempi", "senza i quattro esempi", senza_esempi, senza_il_limite),
        Versione(
            "senza-appunti",
            "senza appunti",
            istruzioni_senza_appunti,
            lambda testo, *_: senza_sezione(senza_il_limite(testo), "appunti"),
        ),
        Versione(
            "senza-umore",
            "senza statistiche né la loro guida",
            istruzioni_senza_umore,
            lambda testo, *_: senza_sezione(senza_il_limite(testo), "stato"),
        ),
        Versione(
            "senza-totali",
            "senza i conti già fatti sul tavolo",
            istruzioni_senza_totali,
            lambda testo, *resto: con_sezione(testo, "tavolo", tavolo_senza_totali(*resto)),
        ),
        Versione(
            "v1a",
            "nella strategia valuta anche la propria controfferta",
            con_la_sua_controfferta,
            senza_il_limite,
        ),
        Versione("v1", "nelle vendite, sul tavolo, la cifra sotto cui ci perde", istruzioni_di_dicembre),
        Versione(
            "v2a",
            "sul tavolo l'ultima offerta è detta sua",
            istruzioni_di_dicembre,
            lambda testo, *resto: con_la_sua_richiesta(senza_il_limite(testo), *resto),
        ),
        Versione("v2", "v1 con quattro righe di stile al posto di sette: è quello che si consegna"),
        Versione(
            "senza-dubbio",
            "senza la riga sulle frasi non verificabili",
            senza_la_riga_del_dubbio,
            senza_il_limite,
        ),
        Versione("v2-ombra", "v2 con il controllore che segna e lascia passare", controllo="ombra"),
        Versione(
            "v1b",
            "sul tavolo l'avviso che la sua offerta è in perdita",
            istruzioni_di_dicembre,
            lambda testo, *resto: con_l_avviso_di_perdita(senza_il_limite(testo), *resto),
        ),
    )
}


def confronta(prima: str, dopo: str) -> str:
    """Le righe diverse tra due testi: «-» se mancano nel secondo, «+» se ci sono solo lì."""
    return "\n".join(
        riga
        for riga in difflib.unified_diff(prima.splitlines(), dopo.splitlines(), lineterm="", n=0)
        if not riga.startswith(("---", "+++", "@@"))
    )
