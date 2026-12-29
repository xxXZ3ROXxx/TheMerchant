# Vale per tutte le prove. Ogni raccolta chiede a Git la versione del codice: sono due comandi, e ripetuti
# in un centinaio di prove costavano più di tutto il resto.

import pytest

import archivio as archivio_modulo


@pytest.fixture(autouse=True)
def senza_git(monkeypatch):
    """La versione del codice è vuota, come su un computer senza Git."""
    monkeypatch.setattr(archivio_modulo, "comando_git", lambda *argomenti: None)
