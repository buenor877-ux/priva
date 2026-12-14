"""Testes do e-mail, lidos de casos/email.json."""

import pytest
from casos import carregar, descricao

from priva.emails import ocultar_email

CASOS = carregar("email")


@pytest.mark.parametrize("caso", CASOS["ocultar"], ids=descricao)
def test_ocultar(caso):
    assert ocultar_email(caso["entrada"]) == caso["esperado"]
