# Il costruttore della richiesta: a ogni turno rimette insieme tutto ciò che il mercante deve sapere,
# perché ogni chiamata al modello parte da zero (RF-3.1). Prima ciò che resta uguale, in fondo ciò che
# cambia: Mistral fa pagare un decimo l'inizio che ha già visto. Prepara anche la richiesta del congedo.

import re

from economia import Intervallo, valore_offerta, valore_per_lui
from istruzioni import componi_istruzioni
from mondo import TipoOggetto
from offerta import OGGETTI_MASSIMI, Offerta
from scenario import Scenario
from somme import somme_dette
from stato import VARIAZIONE_MASSIMA, Statistiche
from trattativa import MessaggioCliente, Trattativa
from viste import (
    EsemplareVisto,
    VistaMercante,
    aumenti_del_mercante,
    esemplare_per_mercante,
    stime_del_mercante,
    vista_mercante,
)

AVVISO_STALLO = "La trattativa è ferma: puoi proporre un pacchetto o uno scambio."
ORDINE_DI_CHIUDERE = (
    "Questa trattativa va avanti da troppo: chiudila adesso, con una battuta che lo faccia capire. "
    "Puoi solo accettare l'ultima offerta del cliente, se ti va bene, oppure rimandare."
)
# Quanti oggetti ricordare per nome al massimo: di più allungherebbe la richiesta senza aiutare.
OGGETTI_DA_RICORDARE = 4
# Quante offerte passate del mercante si ripetono sul tavolo; le altre restano nella conversazione.
OFFERTE_DA_RICORDARE = 4
# Sotto questa pazienza il congedo è brusco, sopra è solo asciutto.
PAZIENZA_BRUSCA = 40

ISTRUZIONI_CONGEDO = """\
Sei {nome}, un mercante. Chi ti conosce dice che parli così: «{come_parla}»

La trattativa con questo cliente è finita, senza accordo. Scrivi solo la battuta con cui lo congedi:
- una o due frasi, dandogli del tu, in tono {tono};
- non accetti niente, non proponi niente e non ti scusi;
- niente numeri, né in cifre né in lettere;
- puoi nominare solo gli oggetti elencati, con il loro nome in codice tra graffe: al cliente compare \
con l'articolo."""


def senza_tag(testo: str) -> str:
    """Il testo su una riga sola e senza parentesi angolari.

    Così un messaggio non può chiudere la sua sezione, aprirne un'altra o fingersi una riga del mercante.
    """
    return " ".join(testo.replace("<", " ").replace(">", " ").split())


def sezione(nome: str, contenuto: str) -> str:
    """Una parte della richiesta, tra i suoi due tag."""
    return f"<{nome}>\n{contenuto}\n</{nome}>"


def intervallo(estremi: Intervallo) -> str:
    """«120–129», oppure «12» se gli estremi coincidono."""
    basso, alto = estremi
    return str(basso) if basso == alto else f"{basso}–{alto}"


def descrivi_esemplare(visto: EsemplareVisto) -> str:
    """Un oggetto come lo vede il mercante: che cos'è, quanto è fatto bene, quanto lo stima."""
    tipo = visto.tipo
    testo = (
        f"{visto.id}: {tipo.nome}, {tipo.categoria}, {tipo.rarita}; "
        f"manifattura {intervallo(visto.manifattura)}; stima {intervallo(visto.stima)} monete"
    )
    if tipo.statistica:
        # La statistica di un oggetto è un decimo della sua manifattura.
        basso, alto = (f"{estremo / 10:g}".replace(".", ",") for estremo in visto.manifattura)
        testo += f"; {tipo.statistica} {basso}–{alto}"
    if tipo.articolo in ("i", "gli", "le"):
        # Dal nome «Ami (scatola)» il modello lo credeva singolare: «gli ami non vale».
        testo += f"; al plurale, «{tipo.articolo} {nome_cercabile(tipo)}»"
    return testo


def dati_trattativa(vista: VistaMercante) -> str:
    """Ciò che il mercante sa della giornata: uguale in tutti i turni della trattativa."""
    bisogni = [
        f"- {bisogno.oggetto.id}: {bisogno.oggetto.nome}; {bisogno.pista}. Per te vale il "
        f"{bisogno.maggiorazione:.0%} in più della tua stima."
        for bisogno in vista.bisogni
    ]
    banco = [f"- {descrivi_esemplare(visto)}" for visto in vista.banco]
    return "\n".join(
        [
            f"Sei al tuo banco, a {vista.citta}.",
            f"La tua giornata, raccontata da chi ti conosce: {'; '.join(vista.giornata)}.",
            "Oggi ti servono, ed è un segreto:",
            *bisogni,
            "Sul banco hai:",
            *banco,
        ]
    )


def in_monete(quante: int) -> str:
    """«1 moneta», «30 monete»."""
    return "1 moneta" if quante == 1 else f"{quante} monete"


def a_parole(offerta: Offerta) -> str:
    """Un'offerta vista dal mercante, con le parole del tavolo e della scheda: che cosa mette ciascuno."""
    tuoi = list(offerta.oggetti_mercante)
    suoi = list(offerta.oggetti_cliente)
    if offerta.monete:
        (suoi if offerta.monete > 0 else tuoi).append(in_monete(abs(offerta.monete)))
    return f"tu metti {' e '.join(tuoi) or 'niente'}, il cliente mette {' e '.join(suoi) or 'niente'}"


def conversazione(trattativa: Trattativa) -> str:
    """Tutte le battute della trattativa, con le offerte.

    Le battute del mercante restano con le graffe, come le ha scritte: accanto ci sono l'offerta
    e i valori dichiarati, che dicono che cosa ha letto il cliente.
    """
    righe = []
    for scambio in trattativa.scambi:
        messaggio, scheda = scambio.cliente, scambio.scheda
        sua = scambio.offerta_del_cliente()
        offerta = f" [offre: {a_parole(sua)}]" if sua else ""
        righe.append(f"Cliente: {senza_tag(messaggio.testo)}{offerta}")
        nota = scheda.azione
        if scheda.offerta:
            nota += f": {a_parole(scheda.offerta)}"
        if scheda.azione == "accetta":
            # Se la trattativa va avanti, l'accordo non c'è stato: il mercante deve saperlo.
            nota += "; il cliente non ha confermato, forse avevi capito male: nessun accordo"
        for valore in scheda.valori_dichiarati:
            nota += f"; dichiari che {valore.oggetto} vale {valore.monete} monete"
        righe.append(f"Tu: {senza_tag(scheda.battuta)} [{nota}]")
    return "\n".join(righe) or "Il cliente è appena arrivato."


def appunti(trattativa: Trattativa) -> str:
    """Le note che il mercante si è lasciato, una per turno."""
    righe = [f"- {senza_tag(appunto)}" for appunto in trattativa.appunti() if appunto.strip()]
    return "\n".join(righe) or "Ancora nessuno."


def stato(statistiche: Statistiche) -> str:
    """Le quattro statistiche all'inizio del turno e, vicino al limite, quanto manca a un'uscita."""
    righe = [", ".join(f"{nome} {valore}" for nome, valore in statistiche)]
    # Il conto lo fa il codice: da solo il modello non si accorgeva di essere arrivato al limite.
    if statistiche.pazienza <= VARIAZIONE_MASSIMA:
        righe.append(f"Se in questo turno la pazienza cala di {statistiche.pazienza} o più, lo cacci.")
    manca = 100 - statistiche.fretta
    if manca <= VARIAZIONE_MASSIMA:
        righe.append(f"Se in questo turno la fretta sale di {manca} o più, rimandi la trattativa.")
    return "\n".join(righe)


def con_totale(voci: list[str], totale: Intervallo) -> str:
    """«tenda 519–534, corda 71–74: in tutto 590–608»; con una voce sola il totale è già scritto."""
    testo = ", ".join(voci) or "niente"
    return f"{testo}: in tutto {intervallo(totale)}" if len(voci) > 1 else testo


def lati(offerta: Offerta, scenario: Scenario) -> tuple[str, str]:
    """Che cosa mettono il mercante e il cliente, pezzo per pezzo, con i totali: il modello non fa somme.

    La differenza tra i due totali non c'è di proposito: letta come un traguardo, spingeva il mercante a
    portarla sopra lo zero nel caso peggiore, anche togliendo 350 monete per un oggetto da 95.
    """
    stime, aumenti = stime_del_mercante(scenario), aumenti_del_mercante(scenario)
    cedi, ricevi = valore_offerta(offerta, stime, aumenti)
    miei = [f"{nome} {intervallo(stime[nome])}" for nome in offerta.oggetti_mercante]
    suoi = [
        f"{nome} {intervallo(valore_per_lui(stime[nome], aumenti.get(nome, 0)))}"
        for nome in offerta.oggetti_cliente
    ]
    if offerta.monete:
        (suoi if offerta.monete > 0 else miei).append(in_monete(abs(offerta.monete)))
    return con_totale(miei, cedi), con_totale(suoi, ricevi)


def conti(offerta: Offerta, scenario: Scenario) -> str:
    """I due lati di un'offerta, uno per riga."""
    tuo, suo = lati(offerta, scenario)
    return f"- tu metti {tuo}\n- il cliente mette {suo}"


def di_quanto_cambia(mia: Offerta, sua: Offerta) -> str | None:
    """Di quanto il cliente cambia l'offerta del mercante, se gli oggetti restano gli stessi.

    I totali c'erano già, ma le due cifre il mercante le confrontava da solo: una volta ha creduto di
    incassare dieci monete che invece pagava, e ha accettato per quello.
    """
    stessi_oggetti = sorted(mia.oggetti_mercante) == sorted(sua.oggetti_mercante) and sorted(
        mia.oggetti_cliente
    ) == sorted(sua.oggetti_cliente)
    if not stessi_oggetti or mia.monete == sua.monete:
        return None
    inizio = "Rispetto alla tua cambiano solo le monete:"
    if mia.monete < 0 < sua.monete:
        return f"{inizio} prima ne mettevi {-mia.monete} tu, ora ne mette {sua.monete} il cliente."
    if sua.monete < 0 < mia.monete:
        return f"{inizio} prima ne metteva {mia.monete} il cliente, ora ne metti {-sua.monete} tu."
    paga_il_mercante = min(mia.monete, sua.monete) < 0
    differenza = abs(sua.monete) - abs(mia.monete)
    return (
        f"{inizio} {'tu metti' if paga_il_mercante else 'il cliente mette'} {in_monete(abs(differenza))} "
        f"in {'più' if differenza > 0 else 'meno'}."
    )


def con_aggiunte(offerta: Offerta, nominati: list[str], scenario: Scenario) -> list[str]:
    """Il totale aggiungendo ciò che il cliente nomina e che sul tavolo non c'è ancora, un oggetto per volta.

    Il mercante decide in una chiamata sola: senza questi conti dovrebbe farli a mente, e li sbaglia.
    """
    stime, aumenti = stime_del_mercante(scenario), aumenti_del_mercante(scenario)
    sul_banco = {esemplare.id for esemplare in scenario.banco}
    righe = []
    for nome in nominati:
        campo = "oggetti_mercante" if nome in sul_banco else "oggetti_cliente"
        presenti = getattr(offerta, campo)
        if nome in presenti or len(presenti) == OGGETTI_MASSIMI:
            continue
        nuova = offerta.model_copy(update={campo: [*presenti, nome]})
        cedi, ricevi = valore_offerta(nuova, stime, aumenti)
        aggiunta = f"{nome} ({intervallo(stime[nome])}) e non cambia altro"
        if nome in sul_banco:
            righe.append(f"Se aggiungi {aggiunta}, tu metti in tutto {intervallo(cedi)}.")
        else:
            righe.append(f"Se il cliente aggiunge {aggiunta}, lui mette in tutto {intervallo(ricevi)}.")
    return righe


def cifra_detta(somma: int, offerta: Offerta, scenario: Scenario) -> str:
    """In uno scambio, i totali con la cifra detta dal cliente: se la vuole dal mercante e se la offre lui.

    Quale dei due casi è vero non lo dice: lo capisce il mercante dalle parole del cliente.
    """
    stime, aumenti = stime_del_mercante(scenario), aumenti_del_mercante(scenario)
    cedi, _ = valore_offerta(offerta.model_copy(update={"monete": -somma}), stime, aumenti)
    _, ricevi = valore_offerta(offerta.model_copy(update={"monete": somma}), stime, aumenti)
    return (
        f"- la cifra {somma}: se sono monete che vuole da te, tu metti in tutto {intervallo(cedi)}; "
        f"se sono monete che ti dà lui, il cliente mette in tutto {intervallo(ricevi)}"
    )


def nominati_ora(
    messaggio: MessaggioCliente,
    tuoi: list[str],
    suoi: list[str],
    adesso: Offerta | None,
    trattativa: Trattativa,
) -> list[str]:
    """Di chi sono gli oggetti nominati nel messaggio e, alla prima proposta, quanto valgono in tutto.

    adesso è l'offerta già sul tavolo, che i conti li ha. Senza, il mercante li faceva a mente: sommava alle
    sue cose le monete che gli chiedevano, le chiamava «ciò che ricevo» e girava le parti dello scambio.
    """
    scenario = trattativa.scenario
    mie, sue, scambio = ", ".join(tuoi), ", ".join(suoi), adesso
    # Più oggetti del limite non possono essere un'offerta sola: resta l'elenco dei nomi.
    if not adesso and max(len(tuoi), len(suoi)) <= OGGETTI_MASSIMI:
        scambio = Offerta(oggetti_mercante=tuoi, oggetti_cliente=suoi, monete=0)
        mie, sue = lati(scambio, scenario)
    righe = []
    if tuoi:
        righe.append(f"- cose tue: {mie}")
    if suoi:
        righe.append(f"- cose sue: {sue}")
    somme = somme_dette(messaggio.testo)
    # In una vendita semplice paga per forza chi non dà oggetti: il dubbio c'è solo in uno scambio, e solo se
    # l'offerta va ricavata dalle parole.
    if (
        not trattativa.compilate
        and scambio
        and scambio.oggetti_mercante
        and scambio.oggetti_cliente
        and len(somme) == 1
    ):
        somma = somme.pop()
        if somma != abs(scambio.monete):
            righe.append(cifra_detta(somma, scambio, scenario))
    return ["\n".join(["Adesso il cliente nomina:", *righe])] if righe else []


def offerte_di_prima(trattativa: Trattativa) -> list[str]:
    """Le offerte che il mercante ha già fatto e poi cambiato: il cliente se le ricorda."""
    fatte = [
        (numero, scambio.scheda.offerta)
        for numero, scambio in enumerate(trattativa.scambi, start=1)
        if scambio.scheda.azione == "controfferta"
    ]
    return [
        f"- turno {numero}: {a_parole(offerta)}" for numero, offerta in fatte[-1 - OFFERTE_DA_RICORDARE : -1]
    ]


def oggetti_offerti(nomi: list[str], scenario: Scenario) -> list[str]:
    """Gli oggetti del cliente come li vede il mercante, solo dopo che li ha messi sul tavolo."""
    aumenti = aumenti_del_mercante(scenario)
    righe = []
    for id_esemplare in nomi:
        visto = esemplare_per_mercante(scenario, id_esemplare)
        riga = f"Del cliente vedi {descrivi_esemplare(visto)}"
        if id_esemplare in aumenti:
            per_lui = intervallo(valore_per_lui(visto.stima, aumenti[id_esemplare]))
            riga += f". Ti serve, quindi per te vale {per_lui} monete"
        righe.append(f"{riga}.")
    return righe


def nome_cercabile(tipo: TipoOggetto) -> str:
    """Il nome come lo scriverebbe un cliente: senza la confezione, «Ami (scatola)», e senza virgolette."""
    return re.sub(r"\s*\(.*?\)|[«»]", "", tipo.nome).lower()


def oggetti_nominati(testo: str, catalogo: list[TipoOggetto]) -> list[str]:
    """Gli oggetti del catalogo che compaiono nel messaggio, con il loro nome in codice.

    Una parola comune può coincidere con un oggetto, come «sale»: è un aiuto per scrivere
    la battuta, quindi uno di troppo non fa danni.
    """
    nomi = {nome_cercabile(tipo): tipo.id for tipo in catalogo}
    # Dal più lungo al più corto, così «spada lunga bilanciata» non si ferma a «spada lunga».
    alternative = "|".join(re.escape(nome) for nome in sorted(nomi, key=len, reverse=True))
    trovati = re.findall(rf"\b(?:{alternative})\b", testo.lower().replace("’", "'"))
    return list(dict.fromkeys(nomi[nome] for nome in trovati))


def senza_cose_di(possessivi: str, testo: str) -> str:
    """Il testo senza ciò che segue questi possessivi: «la mia spada lunga» non è la spada del mercante."""
    return re.sub(rf"\b(?:{possessivi})\s+\w+(?:\s+(?:di\s+)?\w+)?", " ", testo, flags=re.I)


def oggetti_del_banco_nominati(testo: str, scenario: Scenario, catalogo: list[TipoOggetto]) -> list[str]:
    """Gli oggetti del mercante che compaiono nel messaggio.

    Si cercano i nomi di tutto il catalogo: in «arco corto di tasso» non c'è l'arco corto.
    """
    sul_banco = {esemplare.id for esemplare in scenario.banco}
    nominati = oggetti_nominati(senza_cose_di("mio|mia|miei|mie", testo), catalogo)
    return [nome for nome in nominati if nome in sul_banco]


def oggetti_accennati(testo: str, scenario: Scenario) -> list[str]:
    """Gli oggetti del cliente di cui parla lui stesso, anche chiamati con una parola sola: «il mio anello».

    Se sul banco c'è un oggetto che comincia allo stesso modo, la parola sola non basta: «la spada» può
    essere quella del mercante. Serve il nome intero, oppure «mio».
    """
    testo = senza_cose_di("tuo|tua|tuoi|tue", testo)
    suoi = {esemplare.id: nome_cercabile(esemplare.tipo) for esemplare in scenario.cliente.inventario}
    del_banco = {nome_cercabile(esemplare.tipo).split()[0] for esemplare in scenario.banco}
    interi = oggetti_nominati(testo, [e.tipo for e in scenario.banco + scenario.cliente.inventario])
    trovati = []
    for id_esemplare, nome in suoi.items():
        parola = re.escape(nome.split()[0])
        davanti = r"(?:mio|mia|miei|mie)\s+" if nome.split()[0] in del_banco else ""
        if id_esemplare in interi or re.search(rf"\b{davanti}{parola}\b", testo.lower()):
            trovati.append(id_esemplare)
    return trovati


def oggetti_mostrati(trattativa: Trattativa, messaggio: MessaggioCliente) -> list[str]:
    """Gli oggetti del cliente che il mercante ha già visto: quelli che ha offerto o di cui ha parlato."""
    messaggi = [scambio.cliente for scambio in trattativa.scambi] + [messaggio]
    offerte = [scambio.offerta_del_cliente() for scambio in trattativa.scambi] + [messaggio.offerta]
    mostrati = [nome for offerta in offerte if offerta for nome in offerta.oggetti_cliente]
    for detto in messaggi:
        mostrati += oggetti_accennati(detto.testo, trattativa.scenario)
    return list(dict.fromkeys(mostrati))


def limite_di_perdita(mia: Offerta, scenario: Scenario) -> list[str]:
    """In una vendita, da quale cifra in giù il mercante ci perde secondo la sua stessa stima.

    Il confronto da solo lo sbaglia, anche se glielo si chiede: «resto ben sopra la mia stima: 660», con una
    stima di 668–699. Negli scambi non succede, quindi lì la riga non c'è. Non è la soglia del controllore.
    """
    if mia.oggetti_cliente or mia.monete <= 0:
        return []
    (limite, _), _ = valore_offerta(mia, stime_del_mercante(scenario), {})
    return [f"Sotto {in_monete(limite)} ci perdi di sicuro."]


def tavolo(trattativa: Trattativa, messaggio: MessaggioCliente, catalogo: list[TipoOggetto]) -> str:
    """Che cosa c'è sul tavolo e quanto vale, che cosa cambierebbe, e gli oggetti del cliente.

    È la memoria della trattativa: il mercante parte da qui e cambia solo ciò che vuole cambiare.
    """
    scenario = trattativa.scenario
    mia = trattativa.ultima_del_mercante()
    sua = messaggio.offerta or trattativa.ultima_del_cliente()
    adesso = messaggio.offerta or mia or sua
    # Anche quelli di un'offerta passata: il mercante può chiederli ancora, e senza la stima andrebbe a caso.
    # E quelli appena nominati: se il cliente li sta offrendo a voce, il mercante deve sapere quanto valgono.
    mostrati = oggetti_mostrati(trattativa, messaggio)
    tuoi = oggetti_del_banco_nominati(messaggio.testo, scenario, catalogo)
    suoi = oggetti_accennati(messaggio.testo, scenario)
    righe = []
    if mia:
        righe.append(f"Adesso sul tavolo, come l'hai lasciato tu:\n{conti(mia, scenario)}")
        righe += limite_di_perdita(mia, scenario)
        righe += con_aggiunte(mia, list(dict.fromkeys(tuoi + suoi))[:OGGETTI_DA_RICORDARE], scenario)
        prima = offerte_di_prima(trattativa)
        if prima:
            righe.append("\n".join(["Le offerte che hai fatto prima di questa:", *prima]))
    if sua and sua != mia:
        quando = "Offerta del cliente, fatta ora" if messaggio.offerta else "Ultima offerta del cliente"
        righe.append(f"{quando}:\n{conti(sua, scenario)}")
        cambia = di_quanto_cambia(mia, sua) if mia and messaggio.offerta else None
        if cambia:
            righe.append(cambia)
    elif messaggio.offerta:
        # Compilata uguale alla sua: senza dirlo il mercante non saprebbe che il cliente ci sta.
        righe.append("Offerta del cliente, fatta ora: uguale alla tua, ci sta.")
    if not righe:
        righe.append("Nessuna offerta sul tavolo.")
    righe += nominati_ora(messaggio, tuoi, suoi, adesso, trattativa)
    righe += oggetti_offerti(mostrati, scenario)
    # Senza il nome in codice il mercante non saprebbe come scriverli nella battuta.
    noti = {esemplare.id for esemplare in scenario.banco} | {b.oggetto.id for b in scenario.bisogni}
    noti |= set(mostrati)
    altri = [nome for nome in oggetti_nominati(messaggio.testo, catalogo) if nome not in noti]
    if altri:
        nomi = ", ".join(altri)
        righe.append(f"Il cliente nomina anche {nomi}: sul tuo banco non c'è e lui non te lo mostra.")
    return "\n".join(righe)


def promemoria(trattativa: Trattativa, messaggio: MessaggioCliente, catalogo: list[TipoOggetto]) -> str:
    """La regola delle graffe, con i nomi degli oggetti di cui si sta parlando.

    È scritta già nelle istruzioni, ma il modello se ne dimentica proprio per gli oggetti in trattativa:
    ripeterla in fondo, con il nome giusto, costa pochi token.
    Se il cliente dice una somma che non è sul tavolo si aggiunge come scriverla: un prezzo visto in piazza
    non ha un segnaposto, e il modello ne usava uno a caso («il quarzo che si svende a {quarzo}»).
    """
    offerte = [trattativa.ultima_del_mercante(), messaggio.offerta or trattativa.ultima_del_cliente()]
    nomi = oggetti_nominati(messaggio.testo, catalogo)
    nomi += oggetti_accennati(messaggio.testo, trattativa.scenario)
    nomi += [nome for o in offerte if o for nome in o.oggetti_mercante + o.oggetti_cliente]
    testo = "Nella battuta ogni oggetto e ogni somma stanno tra graffe, anche se li hai appena nominati."
    scritti = [f"{{{nome}}}" for nome in dict.fromkeys(nomi)][:OGGETTI_DA_RICORDARE]
    if scritti:
        # Anche con l'offerta giusta, ogni tanto la frase diceva il contrario: «di monete me ne dai 180».
        testo += (
            f" Qui: {', '.join(scritti)}. Le monete della tua offerta sono {{monete_che_dai}} se le metti "
            "tu, {monete_che_ricevi} se le mette il cliente."
        )
    altre = sorted(somme_dette(messaggio.testo) - {abs(o.monete) for o in offerte if o})
    if altre:
        testo += (
            f"\nIl cliente ha detto {' e '.join(str(somma) for somma in altre)}. Le monete della sua offerta "
            "si scrivono {prezzo_cliente}; una somma detta per altro, come un prezzo visto in giro, si "
            "scrive in cifre, senza graffe."
        )
    if altre and scritti:
        valori = ", ".join(f"{{valore_{nome}}}" for nome in dict.fromkeys(nomi))
        testo += f" Se dici quanto vale un oggetto usi {valori}, con la cifra in valori_dichiarati."
    return testo


def componi(
    trattativa: Trattativa,
    messaggio: MessaggioCliente,
    catalogo: list[TipoOggetto],
    stallo: bool = False,
    errore: str | None = None,
) -> list[dict[str, str]]:
    """La richiesta di un turno: le istruzioni nel messaggio di sistema, il resto in quello dell'utente.

    stallo aggiunge il suggerimento di proporre un pacchetto; errore spiega che cosa correggere
    quando il controllore ha respinto la scheda precedente. All'ultimo turno c'è l'ordine di chiudere.
    """
    scenario = trattativa.scenario
    parti = [
        sezione("scenario", dati_trattativa(vista_mercante(scenario))),
        # La conversazione si allunga soltanto in fondo, quindi anche lei si riprende dalla cache.
        sezione("conversazione", conversazione(trattativa)),
        sezione("appunti", appunti(trattativa)),
        sezione("stato", stato(trattativa.statistiche)),
        sezione("tavolo", tavolo(trattativa, messaggio, catalogo)),
    ]
    if stallo:
        parti.append(sezione("avviso", AVVISO_STALLO))
    parti.append(sezione("messaggio_cliente", senza_tag(messaggio.testo)))
    if trattativa.ultimo_turno():
        parti.append(sezione("chiusura", ORDINE_DI_CHIUDERE))
    parti.append(sezione("promemoria", promemoria(trattativa, messaggio, catalogo)))
    if errore:
        parti.append(sezione("errore", errore))
    return [
        {"role": "system", "content": componi_istruzioni(scenario.mercante, trattativa.compilate)},
        {"role": "user", "content": "\n\n".join(parti)},
    ]


def componi_congedo(
    trattativa: Trattativa, messaggio: MessaggioCliente, motivo: str | None = None
) -> list[dict[str, str]]:
    """La richiesta della sola battuta di congedo, dopo il rifiuto imposto (RF-4.5).

    Contiene il modo di parlare, il tono, il motivo, l'ultimo messaggio e i nomi degli oggetti delle ultime
    offerte. Bisogni, stime, statistiche, prezzi e appunti non ci sono: ciò che non sa, non può rivelarlo.
    """
    mercante = trattativa.scenario.mercante
    offerte = [trattativa.ultima_del_mercante(), messaggio.offerta or trattativa.ultima_del_cliente()]
    oggetti = [
        id_esemplare
        for offerta in offerte
        if offerta
        for id_esemplare in offerta.oggetti_mercante + offerta.oggetti_cliente
    ]
    istruzioni = ISTRUZIONI_CONGEDO.format(
        nome=mercante.nome,
        come_parla=mercante.come_parla,
        tono="brusco" if trattativa.statistiche.pazienza < PAZIENZA_BRUSCA else "asciutto",
    )
    parti = [
        # Di solito le due offerte parlano dello stesso oggetto: dict.fromkeys toglie i doppioni.
        sezione("oggetti", ", ".join(f"{{{nome}}}" for nome in dict.fromkeys(oggetti)) or "nessuno"),
        sezione("messaggio_cliente", senza_tag(messaggio.testo)),
    ]
    if motivo:
        parti.insert(0, sezione("motivo", motivo))
    return [{"role": "system", "content": istruzioni}, {"role": "user", "content": "\n\n".join(parti)}]
