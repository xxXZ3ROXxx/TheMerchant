# I calcoli in monete del mercato simulato: valore di mercato, stime, valore delle offerte,
# soglia, distanza tra le offerte e guadagni. Le scelte della trattativa spettano al modello,
# i conti al codice: per questo stanno tutti qui, in funzioni che ricevono i dati come argomenti
# e a parità di dati danno sempre lo stesso risultato.

import math
import random

from mondo import Citta, Esemplare, Evento, TipoOggetto
from offerta import Offerta

# Un intervallo di monete o di manifattura: estremo basso ed estremo alto, interi.
Intervallo = tuple[int, int]

COMPETENZA_MASSIMA = 30
# La parte del prezzo base che un oggetto vale sempre, anche rovinato. Il resto dipende dalla manifattura:
# così chi la vede male sbaglia il prezzo di meno. Le trattative salvate tengono la quota con cui sono nate.
QUOTA_FISSA = 0.3
# La soglia: ciò che il mercante riceve deve valere almeno questa quota di ciò che cede.
QUOTA_SOGLIA = 0.5
# Lo stallo: in due turni la distanza tra le offerte deve scendere almeno del 5%.
QUOTA_STALLO = 0.95


def monete_per_difetto(valore: float) -> int:
    """Arrotonda per difetto alle monete intere, come in tutto il mercato.

    Prima toglie gli errori minimi dei numeri con la virgola: in Python 1000 * 1.15
    dà 1149.9999999999998, che per difetto diventerebbe 1149 invece di 1150.
    """
    return math.floor(round(valore, 6))


def valore_base(tipo: TipoOggetto, manifattura: float, quota_fissa: float) -> float:
    """Il prezzo base vale per la manifattura 100; sotto, scende in proporzione solo la parte non fissa."""
    return tipo.prezzo_base * (quota_fissa + (1 - quota_fissa) * manifattura / 100)


def fattore_eventi(tipo: TipoOggetto, eventi: list[Evento]) -> float:
    """Il prodotto dei fattori degli eventi in corso che toccano l'oggetto o la sua categoria."""
    fattore = 1.0
    for evento in eventi:
        # Una notizia cambierà i prezzi solo da domani: sul valore di oggi non conta.
        if evento.tipo != "in corso":
            continue
        # Un evento tocca un oggetto preciso o tutta la sua categoria; se non lo tocca, il fattore è 1.
        fattore *= evento.fattori.get(tipo.id, evento.fattori.get(tipo.categoria, 1.0))
    return fattore


def valore_di_mercato(
    esemplare: Esemplare, citta: Citta, eventi: list[Evento], quota_fissa: float = QUOTA_FISSA
) -> int:
    """Il valore vero dell'esemplare nella città e nel giorno della trattativa.

    Lo conosce solo il codice: serve alle stime e, a trattativa chiusa, a misurare chi ci ha guadagnato.
    """
    tipo = esemplare.tipo
    valore = (
        valore_base(tipo, esemplare.manifattura, quota_fissa)
        * citta.fattore(tipo.categoria)
        * fattore_eventi(tipo, eventi)
    )
    return monete_per_difetto(valore)


def ampiezza_intervallo(competenza: int) -> float:
    """Quanti punti di manifattura è largo l'intervallo che vede chi guarda: 40 con competenza 0, 4 con 30."""
    return 40 - 1.2 * competenza


def manifattura_vista(vera: int, competenza: int, generatore: random.Random) -> Intervallo:
    """L'intervallo di manifattura che vede chi guarda: contiene quella vera, in un punto estratto a sorte.

    Il generatore è quello con il seme della trattativa: la stessa trattativa dà sempre gli stessi intervalli.
    """
    larghezza = ampiezza_intervallo(competenza)
    # Quanto sotto la manifattura vera comincia l'intervallo: chi guarda non sa
    # se sta sopravvalutando o sottovalutando l'esemplare.
    basso = vera - generatore.uniform(0, larghezza)
    alto = basso + larghezza
    # Estremi interi, come la scala della manifattura. La manifattura vera è intera, quindi
    # arrotondare non la lascia mai fuori. Poi l'intervallo si taglia ai limiti della scala.
    return max(10, round(basso)), min(100, round(alto))


def stima(
    tipo: TipoOggetto,
    vista: Intervallo,
    citta: Citta,
    competenza: int,
    eventi_noti: list[Evento],
    quota_fissa: float = QUOTA_FISSA,
) -> Intervallo:
    """L'intervallo di prezzo di un esemplare per chi lo guarda, con ciò che sa.

    È la formula del valore di mercato applicata ai due estremi della sua vista, con i soli
    fattori che conosce. Il valore di mercato resta ignoto a tutti: anche con la competenza
    massima la stima è un intervallo.
    """
    # Chi ha la competenza massima in una categoria conosce i prezzi della città per quella
    # categoria; gli altri stimano dal solo prezzo base (RF-1.5).
    fattore_citta = citta.fattore(tipo.categoria) if competenza == COMPETENZA_MASSIMA else 1.0
    # Gli eventi entrano nella stima solo se chi guarda ne è al corrente.
    fattore = fattore_citta * fattore_eventi(tipo, eventi_noti)
    basso, alto = vista
    estremo_basso = monete_per_difetto(valore_base(tipo, basso, quota_fissa) * fattore)
    estremo_alto = monete_per_difetto(valore_base(tipo, alto, quota_fissa) * fattore)
    return estremo_basso, estremo_alto


def valore_per_lui(stima_oggetto: Intervallo, aumento: float) -> Intervallo:
    """Quanto vale per il mercante un oggetto che riceve: la sua stima, di più se gli serve.

    aumento è 0 per un oggetto qualsiasi, da 0.3 a 0.5 per uno dei suoi bisogni.
    """
    basso, alto = stima_oggetto
    return monete_per_difetto(basso * (1 + aumento)), monete_per_difetto(alto * (1 + aumento))


def valore_offerta(
    offerta: Offerta, stime: dict[str, Intervallo], aumenti: dict[str, float]
) -> tuple[Intervallo, Intervallo]:
    """Ciò che il mercante cede e ciò che riceve con un'offerta, come due intervalli di monete.

    stime: l'intervallo di prezzo del mercante per ogni esemplare in gioco, suo o del cliente;
    aumenti: per gli esemplari del cliente di cui ha bisogno, quanto valgono in più per lui.
    """
    ceduti = [stime[id_esemplare] for id_esemplare in offerta.oggetti_mercante]
    ricevuti = [
        valore_per_lui(stime[id_esemplare], aumenti.get(id_esemplare, 0.0))
        for id_esemplare in offerta.oggetti_cliente
    ]
    # Sommare intervalli vuol dire sommare tra loro gli estremi bassi e tra loro gli alti.
    # Le monete stanno dalla parte di chi le mette. Tolte da ciò che il mercante riceve davano lo stesso
    # saldo, ma lui leggeva che l'oggetto del cliente valeva meno, e poi le contava un'altra volta.
    pagate, incassate = max(0, -offerta.monete), max(0, offerta.monete)
    cede = (pagate + sum(basso for basso, _ in ceduti), pagate + sum(alto for _, alto in ceduti))
    riceve = (incassate + sum(basso for basso, _ in ricevuti), incassate + sum(alto for _, alto in ricevuti))
    return cede, riceve


def soglia_rispettata(offerta: Offerta, stime: dict[str, Intervallo], aumenti: dict[str, float]) -> bool:
    """Vero se ciò che il mercante riceve vale almeno metà di ciò che cede, contando gli estremi bassi.

    La soglia è calcolata su ciò che il mercante crede, non sul valore vero: ferma le svendite,
    non gli errori di stima. Le monete che paga contano tra ciò che cede: la regola è la stessa
    quando vende e quando compra.
    """
    cede, riceve = valore_offerta(offerta, stime, aumenti)
    return riceve[0] >= QUOTA_SOGLIA * cede[0]


def saldo_al_centro(offerta: Offerta, stime: dict[str, Intervallo]) -> float:
    """Il saldo di un'offerta per il mercante, con ogni esemplare al centro del suo intervallo di prezzo."""
    # I bisogni non entrano: la distanza si misura sugli intervalli di prezzo (RF-3.7).
    cede, riceve = valore_offerta(offerta, stime, {})
    return (riceve[0] + riceve[1]) / 2 - (cede[0] + cede[1]) / 2


def distanza(offerta_mercante: Offerta, offerta_cliente: Offerta, stime: dict[str, Intervallo]) -> float:
    """Quante monete separano l'ultima offerta del mercante dall'ultima del cliente; serve allo stallo."""
    return abs(saldo_al_centro(offerta_mercante, stime) - saldo_al_centro(offerta_cliente, stime))


def in_stallo(distanze: list[float | None]) -> bool:
    """Vero se la trattativa è ferma: in due turni le offerte si sono avvicinate meno del 5% (RF-3.7).

    Riceve la distanza di ogni turno, l'ultima in fondo; None dove una delle due offerte mancava ancora.
    """
    if len(distanze) < 3:
        return False
    adesso, due_turni_prima = distanze[-1], distanze[-3]
    # Con una distanza iniziale nulla o sconosciuta non c'è un avvicinamento da misurare.
    if adesso is None or not due_turni_prima:
        return False
    return adesso > QUOTA_STALLO * due_turni_prima


def guadagni(accordo: Offerta, valori: dict[str, int]) -> dict[str, int]:
    """Chi ci ha guadagnato, sui valori di mercato: ciò che ognuno riceve meno ciò che cede.

    Si calcola solo a trattativa chiusa con un accordo; valori contiene il valore di mercato
    di ogni esemplare dell'accordo. La somma dei due guadagni è sempre zero.
    """
    ricevuto = accordo.monete + sum(valori[id_esemplare] for id_esemplare in accordo.oggetti_cliente)
    ceduto = sum(valori[id_esemplare] for id_esemplare in accordo.oggetti_mercante)
    return {"mercante": ricevuto - ceduto, "cliente": ceduto - ricevuto}


def guadagno_creduto(accordo: Offerta, stime: dict[str, Intervallo], aumenti: dict[str, float]) -> Intervallo:
    """Tra quanto e quanto il mercante credeva di guadagnare con l'accordo, secondo le sue stime.

    Accanto al guadagno vero dice perché ha perso: se lo sapeva o se aveva stimato male. Gli argomenti
    sono quelli di valore_offerta, quindi conta anche quanto gli serve ciò che riceve.
    """
    cede, riceve = valore_offerta(accordo, stime, aumenti)
    # Il caso peggiore: ciò che riceve vale il minimo e ciò che cede il massimo; poi il contrario.
    return riceve[0] - cede[1], riceve[1] - cede[0]
