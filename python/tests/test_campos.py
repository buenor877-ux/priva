"""Testes dos campos marcados e liberados (RF06 e RF07), lidos de casos/campos.json."""

import pytest
from casos import carregar, descricao

from priva.campos import (
    OCULTO,
    devolver_liberados,
    ocultar_campos,
    reservar_liberados,
)
from priva.nucleo import ocultar

CASOS = carregar("campos")


@pytest.mark.parametrize("caso", CASOS["padrao"], ids=descricao)
def test_campos_marcados_por_padrao(caso):
    assert ocultar(caso["entrada"]) == caso["esperado"]


@pytest.mark.parametrize("caso", CASOS["alarme_falso"], ids=descricao)
def test_alarme_falso_de_campos(caso):
    assert ocultar(caso["entrada"]) == caso["entrada"]


@pytest.mark.parametrize("caso", CASOS["com_opcoes"], ids=descricao)
def test_com_campos_extras_e_liberados(caso):
    resultado = ocultar(
        caso["entrada"],
        ocultar_campos_extra=caso.get("ocultar_campos_extra", ()),
        liberar_campos=caso.get("liberar_campos", ()),
    )
    assert resultado == caso["esperado"]


def test_sem_nomes_o_texto_nao_muda():
    assert ocultar_campos("nome: Maria", []) == "nome: Maria"
    assert reservar_liberados("nome: Maria", []) == ("nome: Maria", {})


def test_nomes_vazios_sao_ignorados():
    assert ocultar_campos("nome: Maria", ["", "  "]) == "nome: Maria"


def test_reservar_e_devolver_deixa_o_texto_igual():
    texto = "pedido: 123 e outro_pedido='456'"
    reservado, guardados = reservar_liberados(texto, ["pedido", "outro_pedido"])
    assert "123" not in reservado
    assert "456" not in reservado
    assert devolver_liberados(reservado, guardados) == texto


def test_marcador_falso_no_texto_nao_quebra():
    """Um texto que já traz o marcador interno não pode derrubar nem vazar nada."""
    texto = "pedido: 1\ue0005\ue001 nome: Maria"
    assert ocultar(texto, liberar_campos=["pedido"]) == "pedido: 1\ue0005\ue001 nome: [OCULTO]"


def test_oculto_e_o_texto_do_rf06():
    assert OCULTO == "[OCULTO]"
