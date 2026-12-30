# Prove sui programmi da terminale: ognuno deve almeno partire e spiegare le sue opzioni. Il corpo di un
# programma non lo usa nessun altro file, quindi un nome cambiato altrove si scoprirebbe solo lanciandolo.

import runpy
import sys
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parent.parent / "src"
CON_OPZIONI = [
    "chat",
    "mostra_prove",
    "mostra_scenario",
    "osserva",
    "prova_mercante",
    "prova_modelli",
    "prova_regole",
    "prova_trattative",
    "prove_finali",
    "rivedi",
]


def lancia(monkeypatch, nome, *opzioni):
    monkeypatch.setattr(sys, "argv", [f"{nome}.py", *opzioni])
    runpy.run_path(str(SRC / f"{nome}.py"), run_name="__main__")


@pytest.mark.parametrize("nome", CON_OPZIONI)
def test_ogni_programma_spiega_le_sue_opzioni(nome, monkeypatch, capsys):
    with pytest.raises(SystemExit) as uscita:
        lancia(monkeypatch, nome, "--help")
    assert uscita.value.code == 0
    assert "usage" in capsys.readouterr().out


def test_nessun_programma_dimenticato():
    # server.py e controlla_mondo.py non hanno opzioni.
    con_corpo = {
        f.stem for f in SRC.glob("*.py") if '__name__ == "__main__"' in f.read_text(encoding="utf-8")
    }
    assert con_corpo == {*CON_OPZIONI, "server", "controlla_mondo"}


def test_gli_scenari_e_il_mondo_si_stampano(monkeypatch, capsys):
    lancia(monkeypatch, "controlla_mondo")
    assert "Totale           42" in capsys.readouterr().out
    lancia(monkeypatch, "mostra_scenario", "3")
    letto = capsys.readouterr().out
    assert "IL MERCANTE VEDE" in letto and "IL CLIENTE VEDE" in letto


@pytest.mark.parametrize("nome", ["server", "chat"])
def test_senza_chiave_non_si_parte(nome, monkeypatch):
    monkeypatch.delenv("MISTRAL_API_KEY", raising=False)
    with pytest.raises(SystemExit, match="Manca la chiave"):
        lancia(monkeypatch, nome)
