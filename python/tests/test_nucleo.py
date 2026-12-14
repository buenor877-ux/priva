"""Testes do núcleo inteiro, lidos de casos/geral.json e dos casos de cada tipo."""

import pytest
from casos import carregar, descricao

from priva.nucleo import ocultar

GERAL = carregar("geral")
CASOS_DE_CADA_TIPO = [
    caso for nome in ("cpf", "cnpj", "email", "telefone") for caso in carregar(nome)["ocultar"]
]


@pytest.mark.parametrize("caso", GERAL["varios_dados"], ids=descricao)
def test_varios_dados_na_mesma_frase(caso):
    assert ocultar(caso["entrada"]) == caso["esperado"]


@pytest.mark.parametrize("caso", GERAL["alarme_falso"], ids=descricao)
def test_alarme_falso(caso):
    assert ocultar(caso["entrada"]) == caso["entrada"]


@pytest.mark.parametrize("caso", CASOS_DE_CADA_TIPO, ids=descricao)
def test_o_nucleo_passa_nos_casos_de_cada_tipo(caso):
    assert ocultar(caso["entrada"]) == caso["esperado"]
