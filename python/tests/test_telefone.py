"""Testes do telefone, lidos de casos/telefone.json."""

import pytest
from casos import carregar, descricao

from priva.telefone import ocultar_telefone

CASOS = carregar("telefone")


@pytest.mark.parametrize("caso", CASOS["ocultar"], ids=descricao)
def test_ocultar(caso):
    assert ocultar_telefone(caso["entrada"]) == caso["esperado"]
