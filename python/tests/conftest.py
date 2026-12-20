import pytest


@pytest.fixture(autouse=True)
def sem_chave(monkeypatch):
    """Os testes não dependem da PRIVA_CHAVE que existir no computador de quem roda."""
    monkeypatch.delenv("PRIVA_CHAVE", raising=False)
