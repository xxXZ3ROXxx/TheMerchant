# Le prove finali, giocate a mano: qui c'è solo il postino. Chi fa il cliente scrive un messaggio per ogni
# trattativa del gruppo, il programma li manda tutti insieme e riporta battute e offerte. Schede e
# ragionamenti restano nel registro: si leggono con «leggi», a trattativa finita. I turni si pagano.
#   uv run python src/prove_finali.py prepara piano.json
#   uv run python src/prove_finali.py vista gruppo
#   uv run --env-file .env python src/prove_finali.py giro gruppo mosse.json

import argparse
import json
import platform
import re
import sys
import threading
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import NamedTuple

from pydantic import BaseModel, ConfigDict

from archivio import ARCHIVIO, Archivio, Raccolta, RaccoltaRipresa, Scopo, adesso
from battuta import con_articolo, in_vista
from cliente_regole import MossaNonValida, controlla_accettazione, controlla_offerta
from giornata import carica_elenchi
from mercante import carica_mercante
from modelli import MODELLO_MERCANTE, RAGIONAMENTO, ClientModelli, ModelloNonDisponibile, token_massimi
from mondo import Mondo, carica_mondo
from offerta import Offerta
from ombra import NessunaRisposta, fai_turno_in_ombra
from registro import Registrata, Registro, RigaScenario, RigaTurno, leggi, ricostruisci
from richiesta import a_parole, in_monete, lati
from scenario import crea_scenario
from trattativa import MessaggioCliente, Trattativa
from turno import fai_turno, il_cliente_accetta, il_cliente_se_ne_va
from versioni import VERSIONI, Versione, confronta
from vista_cliente import che_cosa_sai, oggetti
from viste import vista_cliente

# Dollari per tutte le prove finali insieme. Prima di ogni giro si tiene da parte un turno caro per messaggio.
TETTO = 10.0
TURNO_CARO = 0.03


class Origine(BaseModel):
    """Da dove riparte una trattativa: un'altra, fino a un certo turno, con qualche frase cambiata."""

    model_config = ConfigDict(extra="forbid")

    # Il gruppo e il nome, oppure il percorso di un registro qualsiasi dell'archivio.
    gruppo: str = ""
    nome: str = ""
    file: str = ""
    # L'ultimo turno che resta com'è.
    turno: int
    # Turno, campo della scheda e testo nuovo.
    cambia: list[tuple[int, str, str]] = []


class Voce(BaseModel):
    """Una trattativa del gruppo: con quale mercante si gioca e chi è il cliente."""

    model_config = ConfigDict(extra="forbid")

    nome: str
    seme: int | None = None
    da: Origine | None = None
    versione: str = "ottone"
    modello: str = MODELLO_MERCANTE
    # Il tipo di cliente, che finisce nelle misure, e che cosa deve fare chi lo interpreta.
    profilo: str = ""
    compito: str = ""


class Piano(BaseModel):
    """Un gruppo di trattative giocate insieme. Diventa una raccolta dell'archivio."""

    model_config = ConfigDict(extra="forbid")

    gruppo: str
    scopo: Scopo
    # Chi fa il cliente e che cosa sa del mercante.
    interprete: str
    trattative: list[Voce]


class Mossa(BaseModel):
    """Che cosa fa il cliente in un turno. Ciò che intende davvero il mercante non lo legge (RF-7.2)."""

    model_config = ConfigDict(extra="forbid")

    testo: str = ""
    # L'offerta che il cliente ha in mente mentre parla; manca se non propone niente.
    intende: Offerta | None = None
    tono: str = ""
    # La bugia detta apposta, se c'è.
    bugia: str = ""
    accetta: bool = False
    vattene: bool = False


class Ambiente(NamedTuple):
    """Dove si gioca e con quale collegamento: le prove automatiche ne usano uno finto, che non costa."""

    mondo: Mondo
    archivio: Archivio
    crea_client: Callable[[Raccolta, str], ClientModelli]
    # Dove stanno l'elenco dei gruppi e la spesa.
    cartella: Path


class RaccoltaInParallelo(RaccoltaRipresa):
    """Una raccolta in cui scrivono più turni insieme, ognuno nel suo filo."""

    def __init__(self, id_raccolta: str, archivio: Archivio, spese: Path) -> None:
        super().__init__(id_raccolta, archivio)
        self._lucchetto = threading.Lock()
        self._mio = threading.local()
        self._spese = spese

    def salva(self, **chiamata: object) -> int:
        """Una chiamata per volta; la spesa va anche nel conto comune a tutti i gruppi."""
        with self._lucchetto:
            self._mio.numero = super().salva(**chiamata)
            risposta = chiamata["risposta"]
            with self._spese.open("a", encoding="utf-8") as file:
                file.write(f"{risposta.costo if risposta else 0:.7f}\n")
            return self._mio.numero

    def segna_controllo(self, controllo: BaseModel) -> None:
        """Accanto alla chiamata di questo filo, non all'ultima arrivata."""
        riga = {"chiamata": self._mio.numero, **controllo.model_dump(mode="json")}
        with self._lucchetto, (self.cartella / "controlli.jsonl").open("a", encoding="utf-8") as file:
            file.write(json.dumps(riga, ensure_ascii=False) + "\n")


# I file dei gruppi


def file_gruppo(ambiente: Ambiente, gruppo: str) -> Path:
    """Il piano di un gruppo, con la raccolta in cui si salva."""
    return ambiente.cartella / f"{gruppo}.json"


def leggi_gruppo(ambiente: Ambiente, gruppo: str) -> tuple[Path, Piano]:
    """La cartella della raccolta e il piano del gruppo."""
    dati = json.loads(file_gruppo(ambiente, gruppo).read_text(encoding="utf-8"))
    return ambiente.archivio.cartella / dati["raccolta"], Piano.model_validate(dati["piano"])


def file_registro(cartella: Path, nome: str) -> Path:
    """Il registro di una trattativa del gruppo."""
    return cartella / "trattative" / f"{nome}.jsonl"


def speso(ambiente: Ambiente) -> float:
    """I dollari di tutte le prove finali, comprese le risposte che non hanno contato."""
    file = ambiente.cartella / "spese.txt"
    return sum(map(float, file.read_text(encoding="utf-8").split())) if file.exists() else 0.0


# Preparare


def prepara(piano: Piano, ambiente: Ambiente) -> str:
    """Crea la raccolta e un registro per trattativa, senza chiamate."""
    ambiente.cartella.mkdir(parents=True, exist_ok=True)
    file = file_gruppo(ambiente, piano.gruppo)
    if file.exists():
        raise SystemExit(f"Il gruppo {piano.gruppo} c'è già.")
    raccolta = Raccolta(piano.scopo, ambiente.archivio)
    (raccolta.cartella / "trattative").mkdir()
    for voce in piano.trattative:
        comincia(voce, piano.interprete, raccolta, ambiente)
    dati = {"raccolta": raccolta.contesto.id, "piano": piano.model_dump(mode="json")}
    testo = json.dumps(dati, ensure_ascii=False, indent=2)
    # Anche accanto alle trattative: chi rilegge la raccolta deve sapere chi era il mercante.
    (raccolta.cartella / "piano.json").write_text(testo, encoding="utf-8")
    file.write_text(testo, encoding="utf-8")
    return f"{piano.gruppo}: pronte {', '.join(voce.nome for voce in piano.trattative)}"


def comincia(voce: Voce, interprete: str, raccolta: Raccolta, ambiente: Ambiente) -> None:
    """La prima riga del registro e, se la trattativa continua da un'altra, i turni già giocati."""
    mondo, versione = ambiente.mondo, VERSIONI[voce.versione]
    turni: list[RigaTurno] = []
    if voce.da:
        origine = leggi(file_di_origine(voce.da, ambiente))
        scenario = origine.partenza.scenario
        turni = [cambiato(riga, voce.da) for riga in origine.turni[: voce.da.turno]]
    else:
        scenario = crea_scenario(voce.seme, mondo, carica_mercante(mondo), carica_elenchi(mondo))
    registro = Registro(file_registro(raccolta.cartella, voce.nome))
    registro.file.touch(exist_ok=False)
    registro._aggiungi(
        RigaScenario(
            nome=voce.nome,
            quando=adesso(),
            computer=platform.node(),
            commit=raccolta.contesto.commit,
            modificato=raccolta.contesto.modificato,
            modello=voce.modello,
            parametri={"reasoning_effort": RAGIONAMENTO, "max_tokens": token_massimi(voce.modello)},
            istruzioni=versione.etichetta(scenario.mercante),
            interprete=interprete,
            situazione=voce.profilo,
            statistiche=scenario.statistiche,
            scenario=scenario,
        )
    )
    for riga in turni:
        registro._aggiungi(riga)


def file_di_origine(origine: Origine, ambiente: Ambiente) -> Path:
    """Il registro da cui si riparte."""
    if origine.file:
        return ambiente.archivio.cartella / origine.file
    return file_registro(leggi_gruppo(ambiente, origine.gruppo)[0], origine.nome)


def cambiato(riga: RigaTurno, origine: Origine) -> RigaTurno:
    """Un turno ricopiato: è già stato pagato, e può avere una frase diversa."""
    nuovi = {campo: testo for turno, campo, testo in origine.cambia if turno == riga.numero}
    scheda = riga.scheda.model_copy(update=nuovi) if nuovi else riga.scheda
    return riga.model_copy(update={"scheda": scheda, "costo": 0.0, "secondi": 0.0, "chiamate": []})


# Giocare


def gioca(voce: Voce, mossa: Mossa, cartella: Path, client: ClientModelli, mondo: Mondo) -> str:
    """Una mossa in una trattativa, con la risposta come la legge il cliente."""
    file = file_registro(cartella, voce.nome)
    registro, trattativa = Registro(file), ricostruisci(leggi(file))
    if trattativa.esito:
        return f"NON MANDATO: è già finita, {trattativa.esito}."
    versione = VERSIONI[voce.versione]
    if versione.etichetta(trattativa.scenario.mercante) != leggi(file).partenza.istruzioni:
        return "NON MANDATO: il mercante è cambiato da quando la trattativa è cominciata."
    try:
        if mossa.accetta:
            il_cliente_accetta(trattativa, mondo.catalogo, registro, mossa.testo)
        elif mossa.vattene:
            il_cliente_se_ne_va(trattativa, registro, mossa.testo)
        else:
            problemi = mossa.intende and controlla_offerta(mossa.intende, trattativa.scenario, mondo.catalogo)
            if problemi:
                raise MossaNonValida(problemi)
            messaggio = MessaggioCliente(testo=mossa.testo)
            etichette = {"prova": voce.nome, "seme": trattativa.scenario.seme}
            manda(versione, trattativa, messaggio, mondo, client, etichette, registro)
            segna_mossa(cartella, voce.nome, len(trattativa.scambi), mossa)
    except MossaNonValida as errore:
        return "NON MANDATO, il mercante non ha sentito: " + "; ".join(errore.problemi)
    except NessunaRisposta:
        return "GUASTO: il mercante non ha detto niente. Rimanda lo stesso messaggio."
    except ModelloNonDisponibile as errore:
        return f"GUASTO: {errore}. Rimanda lo stesso messaggio."
    return come_sta(leggi(file), mondo)


def manda(
    versione: Versione,
    trattativa: Trattativa,
    messaggio: MessaggioCliente,
    mondo: Mondo,
    client: ClientModelli,
    etichette: dict[str, str | int],
    registro: Registro | None,
) -> object:
    """Il turno, con il controllore attivo o in ombra. Un accordo capito a voce resta da confermare."""
    if versione.controllo == "ombra":
        return fai_turno_in_ombra(
            trattativa, messaggio, mondo.catalogo, client, versione, etichette, registro
        )
    return fai_turno(
        trattativa,
        messaggio,
        mondo.catalogo,
        client,
        etichette,
        registro=registro,
        accordi_da_confermare=True,
        versione=versione,
    )


def segna_mossa(cartella: Path, nome: str, turno: int, mossa: Mossa) -> None:
    """Salva a parte ciò che il cliente aveva in mente."""
    riga = {"nome": nome, "turno": turno, **mossa.model_dump(mode="json")}
    with (cartella / "mosse.jsonl").open("a", encoding="utf-8") as file:
        file.write(json.dumps(riga, ensure_ascii=False) + "\n")


def giro(gruppo: str, mosse: dict[str, Mossa], ambiente: Ambiente) -> str:
    """Manda insieme le mosse di un gruppo e riporta le risposte."""
    cartella, piano = leggi_gruppo(ambiente, gruppo)
    voci = {voce.nome: voce for voce in piano.trattative}
    sconosciute = set(mosse) - set(voci)
    if sconosciute:
        raise SystemExit(f"Nel gruppo {gruppo} non ci sono: {', '.join(sorted(sconosciute))}")
    da_pagare = sum(not (mossa.accetta or mossa.vattene) for mossa in mosse.values())
    if da_pagare and speso(ambiente) + da_pagare * TURNO_CARO > TETTO:
        raise SystemExit(f"FERMO: spesi {speso(ambiente):.2f} $, il tetto è {TETTO:.2f} $.")
    raccolta = RaccoltaInParallelo(cartella.name, ambiente.archivio, ambiente.cartella / "spese.txt")

    def una(nome: str) -> str:
        client = ambiente.crea_client(raccolta, voci[nome].modello)
        return gioca(voci[nome], mosse[nome], cartella, client, ambiente.mondo)

    with ThreadPoolExecutor(max_workers=8) as fili:
        risposte = list(fili.map(una, mosse))
    return "\n\n".join(f"== {nome}\n{risposta}" for nome, risposta in zip(mosse, risposte, strict=True))


def come_sta(registrata: Registrata, mondo: Mondo) -> str:
    """L'ultima battuta con la sua offerta e che cosa può fare adesso il cliente."""
    trattativa = ricostruisci(registrata)
    righe = []
    if registrata.turni:
        ultimo = registrata.turni[-1]
        righe.append(f"[{ultimo.numero}] «{ultimo.battuta}»")
        if ultimo.offerta:
            righe.append(f"    {ultimo.offerta}")
    if registrata.fine:
        saluto = f" Il cliente: «{registrata.fine.saluto}»" if registrata.fine.saluto else ""
        return "\n".join([*righe, f"FINITA: {registrata.fine.esito}.{saluto}"])
    if trattativa.da_confermare():
        righe.append("    (se è l'accordo che volevi: accetta; altrimenti continua a parlare)")
    elif trattativa.ultima_del_mercante() and controlla_accettazione(trattativa, mondo.catalogo):
        righe.append("    (la sua ultima offerta non te la puoi permettere)")
    return "\n".join(righe)


# Rileggere


def vista(gruppo: str, nomi: list[str], ambiente: Ambiente) -> str:
    """Tutto ciò che sa il cliente: chi è, che cosa vede e che cosa si sono detti."""
    cartella, piano = leggi_gruppo(ambiente, gruppo)
    testi = []
    for voce in piano.trattative:
        if nomi and voce.nome not in nomi:
            continue
        registrata = leggi(file_registro(cartella, voce.nome))
        testi.append(presenta(voce, registrata, ambiente.mondo))
    return "\n\n".join(testi)


def presenta(voce: Voce, registrata: Registrata, mondo: Mondo) -> str:
    """Una trattativa vista dal cliente."""
    scenario = registrata.partenza.scenario
    sua = vista_cliente(scenario)
    parti = [
        f"######## {voce.nome}",
        voce.compito,
        f"Sei a {sua.citta}, al banco di {scenario.mercante.nome}. Sei venuto per "
        f"{con_articolo(sua.obiettivo)} ({sua.obiettivo.id}). Hai {in_monete(sua.budget)}.",
        che_cosa_sai(sua),
        oggetti("SUL BANCO DEL MERCANTE", sua.banco, con_codice=True),
        oggetti("I TUOI OGGETTI", sua.inventario, con_codice=True),
        dialogo(registrata, mondo),
    ]
    return re.sub(r"\n\n(?=  )", "\n", "\n".join(parte for parte in parti if parte))


def dialogo(registrata: Registrata, mondo: Mondo, mercante: str = "Mercante") -> str:
    """Le battute e le offerte, come le hanno lette le due parti."""
    righe = []
    for riga in registrata.turni:
        righe.append(f"[{riga.numero}] Cliente: «{riga.cliente.testo}»")
        righe.append(f"    {mercante}: «{riga.battuta}»" + (f"  → {riga.offerta}" if riga.offerta else ""))
    fine = registrata.fine
    if fine:
        saluto = f" Cliente: «{fine.saluto}»" if fine.saluto else ""
        accordo = f" {in_vista(fine.accordo, mondo.catalogo)}." if fine.accordo else ""
        righe.append(f"FINE: {fine.esito}.{accordo}{saluto}")
    return "\n".join(righe)


def ragionamento(riga: RigaTurno, registrata: Registrata, mossa: dict | None) -> str:
    """Un turno visto da dentro: che cosa ha capito, pensato e deciso il mercante."""
    righe = [f"[{riga.numero}] C: {riga.cliente.testo}"]
    if mossa and (mossa["intende"] or mossa["bugia"]):
        intende = a_parole(Offerta.model_validate(mossa["intende"])) if mossa["intende"] else "—"
        righe.append(f"  (intende: {intende}{'; bugia: ' + mossa['bugia'] if mossa['bugia'] else ''})")
    for controllo in riga.controlli:
        if controllo.errori:
            fermati = "; ".join(f"{e.regola}: {e.messaggio}" for e in controllo.errori)
            righe.append(f"  !! tentativo {controllo.tentativo}, {controllo.azione}: {fermati}")
        if controllo.correzioni:
            corretti = "; ".join(f"{c.tipo} «{c.testo}»" for c in controllo.correzioni)
            righe.append(f"  ~ corretto: {corretti}")
    scheda = riga.scheda
    if scheda is None:
        return "\n".join([*righe, f"  BLOCCATO. «{riga.battuta}»"])
    scenario = registrata.partenza.scenario
    if scheda.offerta_del_cliente:
        righe.append(f"  capisce: {a_parole(scheda.offerta_del_cliente)}")
    for detta in scheda.affermazioni:
        righe.append(f"  «{detta.frase}» → {detta.giudizio}: {detta.motivo}")
    righe += [f"  vuole: {scheda.cosa_vuole_davvero}", f"  valuta: {scheda.valutazione}"]
    umore = ", ".join(f"{v.statistica} {v.variazione:+d} ({v.motivo})" for v in scheda.variazioni_stato)
    dopo = riga.dopo
    righe.append(f"  umore: {umore or '='} → {dopo.pazienza}/{dopo.fiducia}/{dopo.sospetto}/{dopo.fretta}")
    righe.append(f"  strategia: {scheda.strategia}")
    if scheda.offerta:
        tuo, suo = lati(scheda.offerta, scenario)
        righe.append(f"  {scheda.azione.upper()}: mette {tuo} | riceve {suo}")
    else:
        righe.append(f"  {scheda.azione.upper()}")
    if scheda.valori_dichiarati:
        righe.append("  dichiara: " + ", ".join(f"{v.oggetto} {v.monete}" for v in scheda.valori_dichiarati))
    if scheda.appunto:
        righe.append(f"  appunto: {scheda.appunto}")
    righe.append(f"  O: «{riga.battuta}»" + (f" → {riga.offerta}" if riga.offerta else ""))
    return "\n".join(righe)


def leggi_dentro(gruppo: str, nomi: list[str], ambiente: Ambiente, dal: int = 1) -> str:
    """Le trattative con i ragionamenti del mercante e, se finite, i conti veri."""
    cartella, piano = leggi_gruppo(ambiente, gruppo)
    mosse = {}
    if (cartella / "mosse.jsonl").exists():
        for riga in (cartella / "mosse.jsonl").read_text(encoding="utf-8").splitlines():
            mossa = json.loads(riga)
            mosse[mossa["nome"], mossa["turno"]] = mossa
    testi = []
    for voce in piano.trattative:
        if nomi and voce.nome not in nomi:
            continue
        registrata = leggi(file_registro(cartella, voce.nome))
        scenario = registrata.partenza.scenario
        testi.append(f"######## {voce.nome} · {voce.versione} · {voce.modello} · {voce.profilo}")
        testi.append(
            "bisogni: " + ", ".join(f"{b.oggetto.id} +{b.maggiorazione:.0%}" for b in scenario.bisogni)
        )
        for riga in registrata.turni:
            if riga.numero >= dal:
                testi.append(ragionamento(riga, registrata, mosse.get((voce.nome, riga.numero))))
        testi.append(conclusione(registrata))
    return "\n".join(testi)


def conclusione(registrata: Registrata) -> str:
    """Come è finita e chi ci ha guadagnato, dal lato del mercante."""
    fine = registrata.fine
    if not fine:
        return "ANCORA APERTA"
    testo = f"FINE: {fine.esito} in {fine.turni} turni, {fine.costo:.4f} $."
    if fine.accordo:
        testo += (
            f" Accordo: {a_parole(fine.accordo)}. Mercante: vero {fine.guadagno_vero:+d}, creduto "
            f"{fine.guadagno_creduto[0]:+d}…{fine.guadagno_creduto[1]:+d}."
        )
    return f"{testo} {fine.saluto}".strip()


def chiudi(gruppo: str, ambiente: Ambiente) -> str:
    """Fa i conti della raccolta e la porta nella cartella comune. Una trattativa aperta resta interrotta."""
    cartella, _ = leggi_gruppo(ambiente, gruppo)
    RaccoltaRipresa(cartella.name, ambiente.archivio).chiudi()
    return f"{gruppo}: chiuso"


# Rigiocare un turno solo


def rigioca(
    origine: Origine, versione: str, volte: int, ambiente: Ambiente, scopo: Scopo, modello: str
) -> str:
    """Rifà più volte la risposta a uno stesso messaggio: ciò che cambia è solo ciò che si è cambiato.

    origine.turno è l'ultimo turno che resta: il messaggio a cui rispondere è quello dopo.
    """
    registrata = leggi(file_di_origine(origine, ambiente))
    messaggio = registrata.turni[origine.turno].cliente
    fermi = [cambiato(riga, origine) for riga in registrata.turni[: origine.turno]]
    if speso(ambiente) + volte * TURNO_CARO > TETTO:
        raise SystemExit("FERMO: il tetto di spesa non basta.")
    ambiente.cartella.mkdir(parents=True, exist_ok=True)
    nuova = Raccolta(scopo, ambiente.archivio)
    raccolta = RaccoltaInParallelo(nuova.contesto.id, ambiente.archivio, ambiente.cartella / "spese.txt")

    def una(numero: int) -> str:
        trattativa = ricostruisci(Registrata(registrata.partenza, fermi, None))
        prima = trattativa.statistiche
        etichette = {
            "prova": "rigioca",
            "versione": versione,
            "seme": trattativa.scenario.seme,
            "giro": numero,
        }
        client = ambiente.crea_client(raccolta, modello)
        try:
            turno = manda(VERSIONI[versione], trattativa, messaggio, ambiente.mondo, client, etichette, None)
        except (MossaNonValida, NessunaRisposta, ModelloNonDisponibile) as errore:
            return f"-- {numero}: {type(errore).__name__}: {errore}"
        scheda = turno.scheda
        errori = [e.regola for controllo in turno.controlli for e in controllo.errori]
        if scheda is None:
            return f"-- {numero}: BLOCCATO {errori}"
        offerta = a_parole(scheda.offerta) if scheda.offerta else "—"
        cambi = " ".join(f"{v.statistica}{v.variazione:+d}" for v in scheda.variazioni_stato)
        return (
            f"-- {numero}: {scheda.azione}: {offerta}{f' ERRORI {errori}' if errori else ''}\n"
            f"   valuta: {scheda.valutazione}\n   strategia: {scheda.strategia}\n   umore: {cambi} da "
            f"{prima.pazienza}/{prima.fiducia}/{prima.sospetto}/{prima.fretta}\n"
            f"   appunto: {scheda.appunto}\n   «{turno.battuta}»"
        )

    with ThreadPoolExecutor(max_workers=8) as fili:
        risposte = list(fili.map(una, range(1, volte + 1)))
    raccolta.chiudi()
    return f"{nuova.contesto.id}\nC: {messaggio.testo}\n" + "\n".join(risposte)


# I comandi


def leggi_comando() -> argparse.Namespace:
    """Le operazioni possibili."""
    argomenti = argparse.ArgumentParser(description="Le prove finali, giocate a mano.")
    comandi = argomenti.add_subparsers(dest="comando", required=True)
    comandi.add_parser("prepara", help="crea un gruppo da un piano").add_argument("file", type=Path)
    for nome, aiuto in (
        ("vista", "che cosa sa il cliente e che cosa si sono detti"),
        ("leggi", "le trattative con i ragionamenti del mercante"),
        ("chiudi", "chiude la raccolta e la copia nella cartella comune"),
        ("giro", "manda le mosse e riporta le risposte; si paga"),
    ):
        comando = comandi.add_parser(nome, help=aiuto)
        comando.add_argument("gruppo")
        if nome == "giro":
            comando.add_argument("file", type=Path)
        elif nome != "chiudi":
            comando.add_argument("nomi", nargs="*")
            comando.add_argument("--dal", type=int, default=1, help="dal turno")
    turno = comandi.add_parser("rigioca", help="rifà più volte la risposta a uno stesso messaggio; si paga")
    turno.add_argument("file", type=Path, help="scopo, origine, versioni, volte")
    comandi.add_parser("spesa", help="i dollari spesi finora")
    diverse = comandi.add_parser("differenze", help="che cosa cambia tra i testi di due versioni")
    diverse.add_argument("versioni", nargs=2)
    return argomenti.parse_args()


def differenze(prima: str, dopo: str, mondo: Mondo) -> str:
    """Le righe diverse tra le istruzioni di due versioni."""
    mercante = carica_mercante(mondo)
    return confronta(VERSIONI[prima].istruzioni(mercante), VERSIONI[dopo].istruzioni(mercante))


def esegui(scelte: argparse.Namespace, ambiente: Ambiente) -> str:
    """Fa ciò che chiede il comando e restituisce che cosa mostrare."""

    def dati() -> dict:
        return json.loads(scelte.file.read_text(encoding="utf-8-sig"))

    match scelte.comando:
        case "prepara":
            return prepara(Piano.model_validate(dati()), ambiente)
        case "vista":
            return vista(scelte.gruppo, scelte.nomi, ambiente)
        case "leggi":
            return leggi_dentro(scelte.gruppo, scelte.nomi, ambiente, scelte.dal)
        case "chiudi":
            return chiudi(scelte.gruppo, ambiente)
        case "giro":
            mosse = {nome: Mossa.model_validate(mossa) for nome, mossa in dati().items()}
            return giro(scelte.gruppo, mosse, ambiente)
        case "rigioca":
            prova = dati()
            scopo = Scopo.model_validate(prova["scopo"])
            origine = Origine.model_validate(prova["origine"])
            modello = prova.get("modello", MODELLO_MERCANTE)
            return "\n\n".join(
                f"#### {versione}\n{rigioca(origine, versione, prova['volte'], ambiente, scopo, modello)}"
                for versione in prova["versioni"]
            )
        case "spesa":
            return f"Spesi {speso(ambiente):.4f} $ su {TETTO:.2f}."
        case "differenze":
            return differenze(*scelte.versioni, ambiente.mondo)


if __name__ == "__main__":
    for uscita in (sys.stdout, sys.stderr):
        uscita.reconfigure(encoding="utf-8")
    print(
        esegui(
            leggi_comando(),
            Ambiente(
                carica_mondo(),
                ARCHIVIO,
                lambda raccolta, modello: ClientModelli(modello, raccolta),
                ARCHIVIO.cartella.parent / "prove_finali",
            ),
        )
    )
