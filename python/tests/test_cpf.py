"""Testes do CPF, lidos do arquivo de casos compartilhado com o C# (casos/cpf.json)."""

import json
from pathlib import Path

import pytest

from priva.cpf import cpf_valido, ocultar_cpf

ARQUIVO_DE_CASOS = Path(__file__).resolve().parents[2] / "casos" / "cpf.json"
CASOS = json.loads(ARQUIVO_DE_CASOS.read_text(encoding="utf-8"))


@pytest.mark.parametrize("caso", CASOS["digito_verificador"], ids=lambda caso: caso["descricao"])
def test_digito_verificador(caso):
    assert cpf_valido(caso["numeros"]) is caso["valido"]


@pytest.mark.parametrize("caso", CASOS["ocultar"], ids=lambda caso: caso["descricao"])
def test_ocultar(caso):
    assert ocultar_cpf(caso["entrada"]) == caso["esperado"]
