"""Lê os arquivos de casos de teste da pasta casos/, compartilhada com o C#."""

import json
from pathlib import Path

PASTA_DE_CASOS = Path(__file__).resolve().parents[2] / "casos"


def carregar(nome: str) -> dict:
    """Devolve o conteúdo de casos/<nome>.json."""
    arquivo = PASTA_DE_CASOS / f"{nome}.json"
    return json.loads(arquivo.read_text(encoding="utf-8"))


def descricao(caso: dict) -> str:
    """Nome de cada caso na saída do pytest."""
    return caso["descricao"]
