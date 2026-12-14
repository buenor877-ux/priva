"""Testes do CNPJ, lidos de casos/cnpj.json."""

import pytest
from casos import carregar, descricao

from priva.cnpj import cnpj_valido, ocultar_cnpj

CASOS = carregar("cnpj")


@pytest.mark.parametrize("caso", CASOS["digito_verificador"], ids=descricao)
def test_digito_verificador(caso):
    assert cnpj_valido(caso["caracteres"]) is caso["valido"]


@pytest.mark.parametrize("caso", CASOS["ocultar"], ids=descricao)
def test_ocultar(caso):
    assert ocultar_cnpj(caso["entrada"]) == caso["esperado"]
