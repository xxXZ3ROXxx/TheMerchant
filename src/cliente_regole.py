# Che cosa può fare chi tratta con il mercante (RNF-6). A parole può dire tutto, anche bugie; le offerte
# invece contengono solo ciò che esiste: i suoi oggetti, quelli del banco e le monete che ha.
# Le stesse regole valgono per una persona e per un cliente simulato, prima di chiamare il modello.

from battuta import con_articolo
from mondo import TipoOggetto
from offerta import Offerta
from richiesta import in_monete
from scenario import Scenario
from trattativa import Trattativa


class MossaNonValida(ValueError):
    """Il cliente ha chiesto qualcosa che non può fare: il turno non parte e il mercante non lo sa."""

    def __init__(self, problemi: list[str], capita: Offerta | None = None, costo: float = 0) -> None:
        """problemi contiene una frase per ogni cosa da correggere, da mostrare a chi tratta.

        capita è l'offerta ricavata dal mercante, se il cliente l'ha detta a voce: per scoprire che non è
        possibile è servita una risposta, e costo dice quanto si è speso.
        """
        super().__init__("; ".join(problemi))
        self.problemi = problemi
        self.capita = capita
        self.costo = costo


def controlla_offerta(offerta: Offerta, scenario: Scenario, catalogo: list[TipoOggetto]) -> list[str]:
    """Tutto ciò che non va in un'offerta del cliente; l'elenco è vuoto se si può mandare."""
    nomi = {tipo.id: con_articolo(tipo) for tipo in catalogo}
    sul_banco = {esemplare.id for esemplare in scenario.banco}
    suoi = {esemplare.id for esemplare in scenario.cliente.inventario}
    problemi = []
    if not offerta.oggetti_mercante and not offerta.oggetti_cliente:
        problemi.append("scegli almeno un oggetto, tuo o del banco")
    for oggetti, disponibili, dove in (
        (offerta.oggetti_mercante, sul_banco, "sul banco del mercante"),
        (offerta.oggetti_cliente, suoi, "tra i tuoi oggetti"),
    ):
        for oggetto in dict.fromkeys(oggetti):
            nome = nomi.get(oggetto, f"«{oggetto}»")
            if oggetto not in disponibili:
                problemi.append(f"{nome}: non c'è {dove}")
            elif oggetti.count(oggetto) > 1:
                problemi.append(f"{nome}: ce n'è uno solo, e l'hai indicato più volte")
    # Se le monete le chiede al mercante, il suo budget non c'entra.
    if offerta.monete > scenario.cliente.budget:
        problemi.append(f"offri {in_monete(offerta.monete)}, ma ne hai {scenario.cliente.budget}")
    return problemi


def controlla_accettazione(trattativa: Trattativa, catalogo: list[TipoOggetto]) -> list[str]:
    """Perché il cliente non può dire di sì all'ultima offerta del mercante; vuoto se può."""
    offerta = trattativa.ultima_del_mercante()
    if offerta is None:
        return ["il mercante non ha ancora fatto un'offerta"]
    return controlla_offerta(offerta, trattativa.scenario, catalogo)
