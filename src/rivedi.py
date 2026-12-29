# Rilegge le trattative salvate, senza chiamare i modelli e senza costi. Senza parole le elenca tutte, con
# l'esito e chi ci ha guadagnato; con una parola del nome mostra il dialogo com'è stato letto dal cliente.
# A richiesta aggiunge ciò che il cliente non ha visto. Si lancia con:
#   uv run python src/rivedi.py
#   uv run python src/rivedi.py paziente --ragionamento --scarti --salva paziente.txt

import argparse
import sys
from pathlib import Path

from archivio import leggi_chiamate, leggi_contesto
from battuta import in_vista
from mondo import TipoOggetto, carica_mondo
from registro import Registrata, RigaEsito, RigaTurno, leggi, trattative
from scheda import Scheda
from stato import Statistiche
from trattativa import MessaggioCliente

CARTE_SCOPERTE = "A CARTE SCOPERTE: chi trattava leggeva i pensieri del mercante, il guadagno non conta."
AVVISO = "ATTENZIONE: qui sotto ci sono anche i segreti delle due parti, che il cliente non ha visto."


def detto_dal_cliente(messaggio: MessaggioCliente, catalogo: list[TipoOggetto]) -> list[str]:
    """Il messaggio e, sotto, l'offerta che l'accompagnava."""
    righe = [f"CLIENTE  {messaggio.testo}"]
    if messaggio.offerta:
        offerta = messaggio.offerta
        # Scritta dal suo lato: prima ciò che dà lui.
        rovescio = offerta.model_copy(
            update={
                "oggetti_mercante": offerta.oggetti_cliente,
                "oggetti_cliente": offerta.oggetti_mercante,
                "monete": -offerta.monete,
            }
        )
        righe.append(f"         Offerta: {in_vista(rovescio, catalogo)}")
    return righe


def detto_dal_mercante(nome: str, riga: RigaTurno) -> list[str]:
    """La battuta e, sotto, l'offerta scritta dal codice."""
    righe = [f"{nome.upper():<8} {riga.battuta}"]
    return righe + [f"         {riga.offerta}"] if riga.offerta else righe


def dialogo(registrata: Registrata, catalogo: list[TipoOggetto]) -> list[str]:
    """La trattativa come l'ha letta il cliente, un blocco per turno, con le note che ha scritto."""
    nome = registrata.partenza.scenario.mercante.nome
    return [
        "\n".join(
            [
                f"{riga.numero}.",
                *detto_dal_cliente(riga.cliente, catalogo),
                *detto_dal_mercante(nome, riga),
                *[f"  NOTA   {nota.testo}" for nota in registrata.note if nota.turno == riga.numero],
            ]
        )
        for riga in registrata.turni
    ]


def finale(fine: RigaEsito | None, catalogo: list[TipoOggetto]) -> str:
    """Come è finita, senza dire chi ci ha guadagnato: il cliente non lo sa."""
    if fine is None:
        return "INTERROTTA: manca la fine, non conta nei risultati."
    righe = [f"CLIENTE  {fine.saluto}"] if fine.saluto else []
    righe.append(f"FINE     {fine.esito}, dopo {fine.turni} turni")
    if fine.accordo:
        righe.append(f"         {in_vista(fine.accordo, catalogo)}")
    return "\n".join(righe)


def con_segno(intervallo: tuple[int, int] | None) -> str:
    """«da -48 a +97»."""
    return f"da {intervallo[0]:+d} a {intervallo[1]:+d}" if intervallo else ""


def umore(statistiche: Statistiche) -> str:
    """«pazienza 70, fiducia 40, sospetto 30, fretta 20»."""
    return ", ".join(f"{nome} {valore}" for nome, valore in statistiche)


def ragionamento(riga: RigaTurno, catalogo: list[TipoOggetto]) -> list[str]:
    """La scheda del turno e come è cambiato l'umore del mercante."""
    righe = [f"  umore prima    {umore(riga.prima)}"]
    if riga.stallo:
        righe.append("  stallo         le offerte non si avvicinano più")
    if riga.scheda is None:
        return righe + ["  turno bloccato: nessuna delle tre schede andava bene"]
    righe += campi(riga.scheda, catalogo)
    righe.append(f"  umore dopo     {umore(riga.dopo)}")
    for corretta in riga.controlli[-1].correzioni:
        righe.append(f"  dal codice     {corretta.tipo}: {corretta.testo}")
    return righe


def campi(scheda: Scheda, catalogo: list[TipoOggetto]) -> list[str]:
    """I campi della scheda, uno per riga, senza quelli che il cliente ha già letto."""
    righe = [f"  ha capito      {scheda.detto_dal_cliente}"]
    if scheda.offerta_del_cliente:
        righe.append(f"  offerta capita {in_vista(scheda.offerta_del_cliente, catalogo)}")
    righe += [f"  affermazione   «{a.frase}»: {a.giudizio}, {a.motivo}" for a in scheda.affermazioni]
    righe += [
        f"  vuole davvero  {scheda.cosa_vuole_davvero}",
        f"  valutazione    {scheda.valutazione}",
    ]
    righe += [
        f"  cambia         {v.statistica} {v.variazione:+d}: {v.motivo}" for v in scheda.variazioni_stato
    ]
    righe += [f"  strategia      {scheda.strategia}", f"  azione         {scheda.azione}"]
    righe += [f"  dichiara       {v.oggetto} vale {v.monete}" for v in scheda.valori_dichiarati]
    return righe + [f"  appunto        {scheda.appunto or '(nessuno)'}"]


def scarti(riga: RigaTurno, chiamate: dict[int, dict]) -> list[str]:
    """Le schede respinte del turno: la regola violata e la battuta, ripresa dall'archivio."""
    righe = []
    for controllo, numero in zip(riga.controlli, riga.chiamate, strict=False):
        for errore in controllo.errori:
            righe.append(f"  SCARTATA {controllo.tentativo}, {errore.regola}: {errore.messaggio}")
        scheda = chiamate[numero]["risposta"]["scheda"] if numero in chiamate else None
        if controllo.errori and scheda:
            righe.append(f"    diceva: {scheda['battuta']}  [{scheda['azione']}, {scheda['offerta']}]")
    return righe


def segreti(registrata: Registrata) -> list[str]:
    """La situazione di partenza vista da fuori: valori veri, bisogni del mercante e budget del cliente."""
    scenario = registrata.partenza.scenario
    righe = [
        AVVISO,
        f"Seme {scenario.seme}, {registrata.partenza.modello}, istruzioni {registrata.partenza.istruzioni}",
        f"Il cliente cerca: {scenario.cliente.obiettivo.nome}, budget {scenario.cliente.budget}",
        "Al mercante servono: "
        + ", ".join(f"{b.oggetto.nome} (+{b.maggiorazione:.0%})" for b in scenario.bisogni),
    ]
    for titolo, esemplari in (
        ("Banco", scenario.banco),
        ("Oggetti del cliente", scenario.cliente.inventario),
    ):
        valori = ", ".join(
            f"{esemplare.tipo.nome} {scenario.valori[esemplare.id]}" for esemplare in esemplari
        )
        righe.append(f"{titolo}, valori veri: {valori}")
    return righe


def conti(fine: RigaEsito) -> list[str]:
    """Chi ci ha guadagnato, visto dal mercante, e quanto è costata la trattativa."""
    righe = [f"Costo {fine.costo:.4f} $, {fine.secondi:.0f} secondi di attesa"]
    if fine.accordo:
        servivano = ", ".join(fine.bisogni_soddisfatti) or "niente"
        righe.append(
            f"Il mercante ha guadagnato {fine.guadagno_vero:+d}; credeva {con_segno(fine.guadagno_creduto)}. "
            f"Di ciò che ha preso gli serviva: {servivano}"
        )
    return righe


def racconta(
    file: Path, catalogo: list[TipoOggetto], con_ragionamento: bool = False, con_scarti: bool = False
) -> str:
    """Una trattativa salvata, pronta da leggere."""
    registrata = leggi(file)
    pezzi = [f"=== {registrata.partenza.nome} · {file.parent.parent.name} ==="]
    if registrata.partenza.situazione:
        pezzi.append(f"Situazione da provare: {registrata.partenza.situazione}")
    if registrata.partenza.carte_scoperte:
        pezzi.append(CARTE_SCOPERTE)
    if con_ragionamento:
        pezzi.append("\n".join(segreti(registrata)))
    chiamate = {riga["numero"]: riga for riga in leggi_chiamate(file.parent.parent)} if con_scarti else {}
    for riga, testo in zip(registrata.turni, dialogo(registrata, catalogo), strict=True):
        righe = [testo]
        if con_scarti:
            righe += scarti(riga, chiamate)
        if con_ragionamento:
            righe += ragionamento(riga, catalogo)
        pezzi.append("\n".join(righe))
    pezzi.append(finale(registrata.fine, catalogo))
    pezzi += [f"GIUDIZIO {nota.testo}" for nota in registrata.note if nota.turno is None]
    if con_ragionamento and registrata.fine:
        pezzi.append("\n".join(conti(registrata.fine)))
    return "\n\n".join(pezzi)


def elenco(file_registri: list[Path]) -> str:
    """Una riga per trattativa: chi faceva il cliente, quanto è durata, come è finita e i guadagni."""
    righe = [
        f"{'Trattativa':<44} {'Cliente':<17} {'Turni':>5}  {'Esito':<23} {'Guadagno':>8}  "
        f"{'Creduto dal mercante':<22} {'Costo $':>7}"
    ]
    for file in file_registri:
        partenza, turni, fine, note = leggi(file)
        cliente = leggi_contesto(file.parent.parent).scopo.cliente
        vero = f"{fine.guadagno_vero:+d}" if fine and fine.accordo else ""
        esito = fine.esito if fine else "interrotta"
        segni = ["offerte compilate"] if partenza.compilate else []
        segni += ["carte scoperte"] if partenza.carte_scoperte else []
        segni += [f"note {len(note)}"] if note else []
        righe.append(
            f"{file.parent.parent.name[:17]} {partenza.nome:<26} {cliente:<17} {len(turni):>5}  "
            f"{esito:<23} {vero:>8}  "
            f"{con_segno(fine.guadagno_creduto) if fine else '':<22} {sum(t.costo for t in turni):>7.4f}"
            f"{'  ' + ', '.join(segni) if segni else ''}"
        )
    return "\n".join(righe)


if __name__ == "__main__":
    argomenti = argparse.ArgumentParser(
        description="Elenca e rilegge le trattative salvate. Non costa nulla."
    )
    argomenti.add_argument("parola", nargs="?", help="una parola del nome o della data; senza, l'elenco")
    argomenti.add_argument(
        "--ragionamento", action="store_true", help="anche le schede, l'umore del mercante e i segreti"
    )
    argomenti.add_argument("--scarti", action="store_true", help="anche le schede respinte, con il motivo")
    argomenti.add_argument("--salva", type=Path, help="scrive in un file di testo invece che sullo schermo")
    scelte = argomenti.parse_args()

    trovate = [
        file
        for file in trattative()
        if not scelte.parola or scelte.parola.lower() in f"{file.parent.parent.name} {file.stem}".lower()
    ]
    if not trovate:
        raise SystemExit("Nessuna trattativa salvata con questo nome.")
    if scelte.parola:
        catalogo = carica_mondo().catalogo
        testo = "\n\n\n".join(racconta(f, catalogo, scelte.ragionamento, scelte.scarti) for f in trovate)
    else:
        testo = elenco(trovate)
    if scelte.salva:
        scelte.salva.write_text(testo + "\n", encoding="utf-8")
        print(f"Scritto in {scelte.salva}")
    else:
        # Il terminale di Windows può non avere tutte le lettere accentate e le virgolette del testo.
        sys.stdout.reconfigure(encoding="utf-8")
        print(testo)
