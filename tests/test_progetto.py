# Prove sulla struttura del progetto. Le regole che proteggono la chiave,
# i registri e i dati di addestramento valgono prima ancora del codice del mercante.

from pathlib import Path

import pytest

RADICE = Path(__file__).resolve().parent.parent


def voci_gitignore():
    """Le voci di .gitignore, senza righe vuote né commenti."""
    testo = (RADICE / ".gitignore").read_text(encoding="utf-8")
    return {riga.strip() for riga in testo.splitlines() if riga.strip() and not riga.startswith("#")}


# La chiave sta in .env (RNF-11); registri e dataset contengono le trattative
# con le richieste intere e non vanno pubblicati (RNF-14).
@pytest.mark.parametrize("voce", [".env", "registri/", "dati/dataset/"])
def test_file_esclusi_da_git(voce):
    assert voce in voci_gitignore()
