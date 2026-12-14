"""Testes do CPF, lidos de casos/cpf.json."""

import pytest
from casos import carregar, descricao

from priva.cpf import cpf_valido, ocultar_cpf

CASOS = carregar("cpf")


@pytest.mark.parametrize("caso", CASOS["digito_verificador"], ids=descricao)
def test_digito_verificador(caso):
    assert cpf_valido(caso["numeros"]) is caso["valido"]


@pytest.mark.parametrize("caso", CASOS["ocultar"], ids=descricao)
def test_ocultar(caso):
    assert ocultar_cpf(caso["entrada"]) == caso["esperado"]
