# Il costruttore della richiesta: a ogni turno rimette insieme tutto ciò che il mercante deve sapere,
# perché ogni chiamata al modello parte da zero (RF-3.1). Prima ciò che resta uguale, in fondo ciò che
# cambia: Mistral fa pagare un decimo l'inizio che ha già visto. Prepara anche la richiesta del congedo.

import re

from economia import Intervallo, valore_offerta, valore_per_lui
from istruzioni import componi_istruzioni
from mondo import TipoOggetto
from offerta import Offerta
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
    """Un'offerta vista dal mercante: che cosa dà e che cosa riceve."""
    dai = list(offerta.oggetti_mercante)
    ricevi = list(offerta.oggetti_cliente)
    if offerta.monete > 0:
        ricevi.append(in_monete(offerta.monete))
    elif offerta.monete < 0:
        dai.append(in_monete(-offerta.monete))
    return f"dai {' e '.join(dai) or 'niente'}, ricevi {' e '.join(ricevi) or 'niente'}"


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


def con_segno(monete: int) -> str:
    """Un saldo in monete con il segno davanti, tranne lo zero."""
    return f"{monete:+d}" if monete else "0"


def conti(offerta: Offerta, scenario: Scenario) -> str:
    """Quanto vale un'offerta per il mercante, bisogni compresi: il modello non deve fare somme."""
    cedi, ricevi = valore_offerta(offerta, stime_del_mercante(scenario), aumenti_del_mercante(scenario))
    # Il caso peggiore: ciò che riceve vale il minimo e ciò che cede il massimo. Il migliore è il contrario.
    peggiore, migliore = ricevi[0] - cedi[1], ricevi[1] - cedi[0]
    saldo = con_segno(peggiore)
    if migliore != peggiore:
        saldo = f"da {con_segno(peggiore)} a {con_segno(migliore)}"
    return (
        f"Per te ciò che cedi vale {intervallo(cedi)} monete e ciò che ricevi {intervallo(ricevi)}: "
        f"il saldo è {saldo}."
    )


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


def oggetti_accennati(testo: str, scenario: Scenario) -> list[str]:
    """Gli oggetti del cliente di cui parla lui stesso, anche chiamati con una parola sola: «il mio anello».

    Se sul banco c'è un oggetto che comincia allo stesso modo, la parola sola non basta: «la spada» può
    essere quella del mercante. Serve il nome intero, oppure «mio».
    """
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


def tavolo(trattativa: Trattativa, messaggio: MessaggioCliente, catalogo: list[TipoOggetto]) -> str:
    """Le ultime due offerte con i loro conti, gli oggetti offerti e quelli che il mercante non ha."""
    scenario = trattativa.scenario
    mia = trattativa.ultima_del_mercante()
    sua = messaggio.offerta or trattativa.ultima_del_cliente()
    # Anche quelli di un'offerta passata: il mercante può chiederli ancora, e senza la stima andrebbe a caso.
    # E quelli appena nominati: se il cliente li sta offrendo a voce, il mercante deve sapere quanto valgono.
    mostrati = oggetti_mostrati(trattativa, messaggio)
    righe = []
    if mia:
        righe.append(f"La tua ultima offerta: {a_parole(mia)}. {conti(mia, scenario)}")
    if sua:
        quando = "Offerta del cliente, fatta ora" if messaggio.offerta else "Ultima offerta del cliente"
        righe.append(f"{quando}: {a_parole(sua)}. {conti(sua, scenario)}")
    righe += oggetti_offerti(mostrati, scenario)
    if not righe:
        righe.append("Nessuna offerta sul tavolo.")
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
        testo += f" Qui: {', '.join(scritti)}, {{prezzo}}."
    altre = sorted(somme_dette(messaggio.testo) - {abs(o.monete) for o in offerte if o})
    if altre:
        testo += (
            f"\nIl cliente ha detto {' e '.join(str(somma) for somma in altre)}. La sua offerta si scrive "
            "{prezzo_cliente}; una somma detta per altro, come un prezzo visto in giro, si scrive in cifre, "
            "senza graffe."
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
        {"role": "system", "content": componi_istruzioni(scenario.mercante)},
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
