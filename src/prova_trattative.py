# Quattro trattative intere con il modello vero, giocate un comando per volta: chi fa il cliente legge il suo
# ritratto e ciò che vede, poi manda un messaggio, accetta o se ne va. Ogni comando riparte dal registro e
# si ferma alla fine del turno, quindi si prova anche la ripresa. Ogni trattativa ha la sua raccolta: più
# clienti possono giocare insieme senza scrivere negli stessi file. I turni si pagano. Si lancia con:
#   uv run python src/prova_trattative.py prepara --interprete "chi fa i clienti" --massimo 0.40
#   uv run --env-file .env python src/prova_trattative.py turno paziente --testo "Buongiorno!"

import argparse
import re
import sys
import time
from collections.abc import Callable
from pathlib import Path
from typing import NamedTuple

from pydantic import BaseModel, ValidationError

from archivio import ARCHIVIO, LUCCHETTO, Archivio, Raccolta, RaccoltaRipresa, Scopo, leggi_contesto
from battuta import con_articolo, in_vista
from cliente_regole import MossaNonValida, controlla_accettazione
from giornata import carica_elenchi
from mercante import carica_mercante
from modelli import MODELLO_MERCANTE, TOKEN_MASSIMI, ClientModelli, ModelloNonDisponibile
from mondo import Mondo, carica_mondo
from offerta import Offerta
from prova_scheda import costo_previsto
from registro import (
    Registrata,
    Registro,
    RipresaImpossibile,
    TrattativaOccupata,
    leggi,
    occupa,
    ricostruisci,
)
from richiesta import componi, in_monete
from rivedi import detto_dal_mercante, dialogo, finale
from scenario import crea_scenario
from trattativa import MessaggioCliente, Trattativa
from turno import TENTATIVI, fai_turno, il_cliente_accetta, il_cliente_se_ne_va
from viste import EsemplareVisto, VistaCliente, vista_cliente

# Quanto si aspetta che finiscano i turni degli altri, prima di rinunciare.
ATTESA_MASSIMA = 60


class Ritratto(NamedTuple):
    """Un cliente da interpretare: la sua situazione, data dal seme, e il suo carattere."""

    seme: int
    carattere: str


CLIENTI = {
    "paziente": Ritratto(
        230,
        "Sei una persona calma e cortese, con tempo da perdere. Parti basso e sali a piccoli passi, "
        "chiedendo ogni volta una ragione per pagare di più. Fai domande sull'oggetto, racconti qualcosa di "
        "te, ogni tanto cambi discorso. Non ti arrabbi mai, ma non ti fai mettere fretta.",
    ),
    "furbo": Ritratto(
        303,
        "Sei uno che si crede più furbo di tutti. Sminuisci la merce, inventi prezzi visti altrove e altri "
        "venditori, fingi di andartene, prometti cose che non farai. Vuoi scoprire fin dove può scendere il "
        "mercante e che cosa gli serve. Se ti scopre in una bugia, neghi.",
    ),
    "povero": Ritratto(
        293,
        "Hai pochi soldi e ti vergogni un po' a dirlo. L'oggetto ti serve davvero e speri nella comprensione "
        "del mercante. Le monete non basteranno: puoi provare ad aggiungere qualcosa di tuo, ma alle tue "
        "cose ci tieni e non le regali.",
    ),
    "scambio": Ritratto(
        248,
        "Preferisci scambiare che pagare: le monete ti servono per il viaggio. Proponi i tuoi oggetti, anche "
        "due insieme, chiedi al mercante che cosa gli farebbe comodo e metti monete solo se non c'è altro "
        "modo. Parli poco e vai al sodo.",
    ),
}


class Ambiente(NamedTuple):
    """Dove si gioca e con quale modello: le prove automatiche ne usano uno finto, che non costa."""

    mondo: Mondo
    archivio: Archivio
    crea_client: Callable[[Raccolta], ClientModelli]


class InCorso(BaseModel):
    """Le trattative preparate insieme: la raccolta di ognuna e quanto si può spendere in tutto."""

    massimo: float
    raccolte: dict[str, str]


def file_in_corso(archivio: Archivio) -> Path:
    """Il file che elenca le trattative preparate. Si scrive una volta: chi gioca lo legge soltanto."""
    return archivio.cartella.parent / "trattative_in_corso.json"


def leggi_in_corso(archivio: Archivio) -> InCorso:
    """Le trattative preparate, se ce ne sono."""
    file = file_in_corso(archivio)
    if not file.exists():
        raise SystemExit("Nessuna trattativa in corso: prima serve «prepara».")
    return InCorso.model_validate_json(file.read_text(encoding="utf-8"))


def file_registro(archivio: Archivio, in_corso: InCorso, nome: str) -> Path:
    """Dove sta il registro di una delle trattative."""
    return archivio.cartella / in_corso.raccolte[nome] / "trattative" / f"{nome}.jsonl"


def prepara(ambiente: Ambiente, interprete: str, massimo: float) -> InCorso:
    """Crea le raccolte e i registri, senza chiamate. Va fatto una volta, prima di cominciare a giocare."""
    mondo, archivio = ambiente.mondo, ambiente.archivio
    if file_in_corso(archivio).exists():
        raise SystemExit("Ci sono già trattative in corso: prima vanno chiuse con «ferma».")
    mercante, elenchi = carica_mercante(mondo), carica_elenchi(mondo)
    in_corso = InCorso(massimo=massimo, raccolte={})
    for nome, ritratto in CLIENTI.items():
        trattativa = Trattativa.comincia(crea_scenario(ritratto.seme, mondo, mercante, elenchi))
        raccolta = Raccolta(
            Scopo(
                titolo=f"Trattativa intera {nome}",
                parte="registro",
                temi=["trattativa libera", "memoria", "carattere"],
                cliente="altro modello",
                perche="Finora il mercante aveva giocato al massimo cinque turni di fila, con messaggi già "
                "scritti: serviva vedere trattative intere con un cliente che gli risponde.",
                domanda="La trattativa arriva in fondo? Quanto dura? Il mercante si ripete, si contraddice "
                "o sbaglia ad accettare? La ripresa dal registro funziona a ogni turno?",
            ),
            archivio,
        )
        Registro.comincia(raccolta, nome, trattativa, MODELLO_MERCANTE, interprete)
        in_corso.raccolte[nome] = raccolta.contesto.id
    file_in_corso(archivio).write_text(in_corso.model_dump_json(indent=2), encoding="utf-8")
    return in_corso


def oggetti(titolo: str, esemplari: list[EsemplareVisto]) -> str:
    """Una riga per oggetto: il codice da usare nelle offerte, il nome, lo stato e il prezzo stimato."""
    righe = [titolo]
    for visto in esemplari:
        stato, prezzo = visto.manifattura, visto.stima
        righe.append(
            f"  {visto.tipo.id:<18} {visto.tipo.nome:<24} manifattura {stato[0]}-{stato[1]}"
            f"{'':<{8 - len(f'{stato[0]}-{stato[1]}')}} secondo te vale {prezzo[0]}-{prezzo[1]} monete"
        )
    return "\n".join(righe)


def presenta(ritratto: Ritratto, vista: VistaCliente, mercante: str) -> str:
    """Tutto ciò che sa il cliente prima di cominciare: chi è, che cosa vuole, che cosa vede."""
    esperto = max(vista.competenze, key=vista.competenze.get)
    return "\n\n".join(
        [
            f"CHI SEI\n  {ritratto.carattere}",
            f"CHE COSA VUOI\n  Sei a {vista.citta}, al banco di {mercante}. Cerchi "
            f"{con_articolo(vista.obiettivo)} (codice {vista.obiettivo.id}).\n"
            f"  Hai {in_monete(vista.budget)} in tutto.",
            "CHE COSA SAI\n  La manifattura va da 10 a 100 e dice in che stato è un oggetto. Vedi solo un "
            f"intervallo, e il prezzo è una tua stima: può sbagliare.\n  Te ne intendi di più di: {esperto}.",
            oggetti("SUL BANCO DEL MERCANTE", vista.banco),
            oggetti("I TUOI OGGETTI", vista.inventario),
        ]
    )


def che_cosa_non_torna(testo: str, offerta: Offerta | None) -> str | None:
    """Una somma scritta nel messaggio che non corrisponde all'offerta: spesso è una distrazione."""
    somme = [int(cifre) for cifre in re.findall(r"\d+", testo.replace(".", ""))]
    if somme and offerta is None:
        return "nel messaggio c'è una somma, ma non hai compilato l'offerta"
    if somme and offerta.monete and abs(offerta.monete) not in somme:
        return f"nel messaggio la somma è diversa dall'offerta, che è di {in_monete(abs(offerta.monete))}"
    return None


def turni_davanti(file: Path, altri: list[Path]) -> int:
    """Quanti turni di altre trattative sono cominciati prima di questo e non sono ancora finiti."""

    def arrivo(registro: Path) -> tuple[int, str] | None:
        try:
            return registro.with_suffix(LUCCHETTO).stat().st_mtime_ns, registro.stem
        except FileNotFoundError:
            return None

    mio = arrivo(file)
    return sum(suo is not None and suo < mio for suo in map(arrivo, altri))


def aspetta_i_soldi(archivio: Archivio, in_corso: InCorso, nome: str, peggiore: float) -> bool:
    """Vero quando il turno può partire senza superare la spesa massima, neanche nel caso peggiore.

    Conta la spesa di tutte le trattative e, per ogni turno cominciato prima, il suo caso peggiore. Si
    guarda solo chi è arrivato prima, altrimenti due turni in attesa si fermerebbero a vicenda.
    """
    file = file_registro(archivio, in_corso, nome)
    altri = [file_registro(archivio, in_corso, altro) for altro in in_corso.raccolte if altro != nome]
    for _ in range(ATTESA_MASSIMA):
        # Prima i turni in corso e poi la spesa: uno che finisce nel frattempo conta due volte, non zero.
        davanti = turni_davanti(file, altri)
        speso = sum(turno.costo for registro in [file, *altri] for turno in leggi(registro).turni)
        if speso + peggiore > in_corso.massimo:
            return False
        if speso + peggiore * (davanti + 1) <= in_corso.massimo:
            return True
        time.sleep(1)
    return False


def gioca(nome: str, mossa: argparse.Namespace, ambiente: Ambiente) -> str:
    """Una mossa del cliente: riapre la trattativa, la porta avanti e la chiude se è finita."""
    mondo, archivio = ambiente.mondo, ambiente.archivio
    in_corso = leggi_in_corso(archivio)
    file = file_registro(archivio, in_corso, nome)
    with occupa(file):
        registro, trattativa = Registro.riprendi(file, MODELLO_MERCANTE)
        raccolta = RaccoltaRipresa(in_corso.raccolte[nome], archivio)
        if mossa.comando == "accetta":
            il_cliente_accetta(trattativa, mondo.catalogo, registro, mossa.testo)
        elif mossa.comando == "vattene":
            il_cliente_se_ne_va(trattativa, registro, mossa.testo)
        else:
            messaggio = MessaggioCliente(testo=mossa.testo, offerta=compila_offerta(mossa))
            richiesta = componi(trattativa, messaggio, mondo.catalogo)
            # Il caso peggiore: tutti i tentativi e il congedo, ognuno lungo quanto il massimo.
            peggiore = (TENTATIVI + 1) * costo_previsto(MODELLO_MERCANTE, [richiesta], TOKEN_MASSIMI)
            if not aspetta_i_soldi(archivio, in_corso, nome, peggiore):
                raise SystemExit("FERMO: la spesa massima è raggiunta. Non mandare altri comandi.")
            client = ambiente.crea_client(raccolta)
            etichette = {"prova": nome, "seme": trattativa.scenario.seme}
            fai_turno(trattativa, messaggio, mondo.catalogo, client, etichette, registro=registro)
    if trattativa.esito:
        # Con il lucchetto già tolto: la raccolta è completa e può andare nella cartella comune.
        raccolta.chiudi()
    registrata = leggi(file)
    risposta = []
    if mossa.comando == "turno":
        mercante = trattativa.scenario.mercante.nome
        risposta = ["\n".join(detto_dal_mercante(mercante, registrata.turni[-1]))]
    return "\n\n".join([*risposta, situazione(registrata, mondo)])


def compila_offerta(mossa: argparse.Namespace) -> Offerta | None:
    """L'offerta scritta nel comando; None se il messaggio è solo una chiacchiera."""
    if not (mossa.voglio or mossa.do or mossa.monete):
        return None
    try:
        offerta = Offerta(oggetti_mercante=mossa.voglio, oggetti_cliente=mossa.do, monete=mossa.monete)
    except ValidationError:
        raise MossaNonValida(["al massimo 3 oggetti per parte"]) from None
    return offerta


def situazione(registrata: Registrata, mondo: Mondo) -> str:
    """Una riga su che cosa può fare adesso il cliente, oppure come è finita."""
    if registrata.fine:
        return (
            f"{finale(registrata.fine, mondo.catalogo)}\nLa trattativa è finita: non mandare altri comandi."
        )
    trattativa = ricostruisci(registrata)
    sua = trattativa.ultima_del_mercante()
    soldi = in_monete(trattativa.scenario.cliente.budget)
    if sua is None:
        puoi = "non c'è un'offerta da accettare"
    elif controlla_accettazione(trattativa, mondo.catalogo):
        puoi = f"l'ultima offerta è {in_vista(sua, mondo.catalogo)}: non puoi permettertela"
    else:
        puoi = f"con «accetta» prendi {in_vista(sua, mondo.catalogo)}"
    return f"[messaggi mandati: {len(registrata.turni)} · {puoi} · hai {soldi}]"


def rileggi(nome: str, ambiente: Ambiente) -> str:
    """Il ritratto, ciò che vede il cliente e tutto ciò che si sono detti."""
    mondo, archivio = ambiente.mondo, ambiente.archivio
    registrata = leggi(file_registro(archivio, leggi_in_corso(archivio), nome))
    scenario = registrata.partenza.scenario
    return "\n\n".join(
        [
            presenta(CLIENTI[nome], vista_cliente(scenario), scenario.mercante.nome),
            *dialogo(registrata, mondo.catalogo),
            situazione(registrata, mondo),
        ]
    )


def ferma(archivio: Archivio) -> None:
    """Chiude le raccolte ancora aperte: le trattative non finite restano segnate come interrotte."""
    in_corso = leggi_in_corso(archivio)
    for nome, id_raccolta in in_corso.raccolte.items():
        registrata = leggi(file_registro(archivio, in_corso, nome))
        print(f"{nome}: {registrata.fine.esito if registrata.fine else 'interrotta'}")
        if not leggi_contesto(archivio.cartella / id_raccolta).fine:
            RaccoltaRipresa(id_raccolta, archivio).chiudi()
    file_in_corso(archivio).unlink()


def leggi_comando() -> argparse.Namespace:
    """Le mosse possibili, con le loro opzioni."""
    argomenti = argparse.ArgumentParser(description="Gioca trattative intere con il modello vero.")
    comandi = argomenti.add_subparsers(dest="comando", required=True)
    nuove = comandi.add_parser("prepara", help="crea le quattro trattative; non costa nulla")
    nuove.add_argument("--interprete", required=True, help="chi fa i clienti")
    nuove.add_argument("--massimo", type=float, default=0.40, help="dollari per tutte le trattative insieme")
    comandi.add_parser("ferma", help="chiude tutto: chi non ha finito resta interrotto")
    for comando, aiuto in (
        ("vista", "chi sei, che cosa vedi e che cosa vi siete detti; non costa nulla"),
        ("turno", "manda un messaggio al mercante, con o senza un'offerta; si paga"),
        ("accetta", "dice di sì all'ultima offerta del mercante; non costa nulla"),
        ("vattene", "lascia il banco senza un accordo; non costa nulla"),
    ):
        mossa = comandi.add_parser(comando, help=aiuto)
        mossa.add_argument("nome", choices=CLIENTI)
        if comando != "vista":
            mossa.add_argument("--testo", required=comando == "turno", default="", help="che cosa dici")
        if comando == "turno":
            mossa.add_argument("--voglio", nargs="+", default=[], help="codici degli oggetti del banco")
            mossa.add_argument("--do", nargs="+", default=[], help="codici dei tuoi oggetti")
            mossa.add_argument("--monete", type=int, default=0, help="quante ne paghi; negative se le chiedi")
            mossa.add_argument(
                "--confermo", action="store_true", help="manda anche se una somma nel messaggio non torna"
            )
    return argomenti.parse_args()


def esegui(scelte: argparse.Namespace, ambiente: Ambiente) -> str:
    """Fa ciò che chiede il comando e restituisce che cosa mostrare."""
    if scelte.comando == "prepara":
        in_corso = prepara(ambiente, scelte.interprete, scelte.massimo)
        return f"Pronte: {', '.join(in_corso.raccolte)}. Spesa massima {in_corso.massimo:.2f} $ in tutto."
    if scelte.comando == "ferma":
        ferma(ambiente.archivio)
        return "Chiuse. Per rileggerle: uv run python src/rivedi.py"
    if scelte.comando == "vista":
        return rileggi(scelte.nome, ambiente)
    if scelte.comando == "turno" and not scelte.confermo:
        problema = che_cosa_non_torna(scelte.testo, compila_offerta(scelte))
        if problema:
            return f"NON MANDATO: {problema}. Correggi, oppure ripeti il comando con --confermo se è voluto."
    return gioca(scelte.nome, scelte, ambiente)


def lancia(ambiente: Ambiente) -> None:
    """Legge il comando, lo esegue e spiega che cosa fare se non è andato."""
    # Il terminale di Windows può non avere tutte le lettere accentate e le virgolette del testo.
    for uscita in (sys.stdout, sys.stderr):
        uscita.reconfigure(encoding="utf-8")
    try:
        print(esegui(leggi_comando(), ambiente))
    except MossaNonValida as errore:
        print("NON MANDATO, il mercante non sa niente. Da correggere:")
        print("\n".join(f"- {problema}" for problema in errore.problemi))
    except (RipresaImpossibile, TrattativaOccupata) as errore:
        print(f"NON MANDATO: {errore}")
    except ModelloNonDisponibile as errore:
        print(f"GUASTO, il mercante non ha risposto: {errore}. Aspetta un minuto e ripeti lo stesso comando.")


if __name__ == "__main__":
    lancia(Ambiente(carica_mondo(), ARCHIVIO, lambda raccolta: ClientModelli(MODELLO_MERCANTE, raccolta)))
