"""Testes da regra de contexto e dos campos novos, lidos de casos/contexto.json (ADR 0007)."""

import pytest
from casos import carregar, descricao

from priva.nucleo import ocultar

CASOS = carregar("contexto")


@pytest.mark.parametrize("caso", CASOS["ocultar"], ids=descricao)
def test_ocultar_pelo_contexto(caso):
    assert ocultar(caso["entrada"]) == caso["esperado"]


@pytest.mark.parametrize("caso", CASOS["alarme_falso"], ids=descricao)
def test_alarme_falso(caso):
    assert ocultar(caso["entrada"]) == caso["entrada"]


def test_campo_liberado_vence_o_contexto():
    assert ocultar("telefone: 3333-0000", liberar_campos=["telefone"]) == "telefone: 3333-0000"
