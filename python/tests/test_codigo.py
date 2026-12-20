"""Testes do código estável (RF08 e RNF05), lidos de casos/codigo.json."""

import io
import logging
import warnings

import pytest
from casos import carregar, descricao

from priva.codigo import TAMANHO_MINIMO_DA_CHAVE, ler_chave, rotulo
from priva.log import proteger
from priva.nucleo import ocultar

CASOS = carregar("codigo")
CHAVE = CASOS["chave_de_teste"]


@pytest.fixture
def com_chave(monkeypatch):
    monkeypatch.setenv("PRIVA_CHAVE", CHAVE)


@pytest.mark.parametrize("caso", CASOS["com_chave"], ids=descricao)
def test_com_chave(com_chave, caso):
    assert ocultar(caso["entrada"]) == caso["esperado"]


def test_sem_chave_nao_ha_codigo():
    assert ocultar("CPF 123.456.789-09") == "CPF [CPF]"


def test_outra_chave_gera_outro_codigo():
    assert rotulo("CPF", "12345678909", CHAVE) != rotulo("CPF", "12345678909", "x" * 32)


def test_o_tipo_entra_na_conta():
    assert rotulo("CPF", "12345678909", CHAVE)[-9:] != rotulo("NUMERO", "12345678909", CHAVE)[-9:]


def test_chave_no_tamanho_minimo_e_aceita(monkeypatch):
    monkeypatch.setenv("PRIVA_CHAVE", "a" * TAMANHO_MINIMO_DA_CHAVE)
    assert ler_chave() == "a" * TAMANHO_MINIMO_DA_CHAVE


def test_chave_curta_e_recusada(monkeypatch):
    monkeypatch.setenv("PRIVA_CHAVE", "a" * (TAMANHO_MINIMO_DA_CHAVE - 1))
    assert ler_chave() is None
    assert ocultar("123.456.789-09") == "[CPF]"


def test_proteger_avisa_sobre_chave_curta_sem_mostrar_a_chave(monkeypatch):
    monkeypatch.setenv("PRIVA_CHAVE", "segredo-curto")
    logger = logging.getLogger("teste.chave_curta")
    logger.handlers.clear()

    with pytest.warns(UserWarning, match="foi ignorada") as avisos:
        proteger(logger)

    assert "segredo-curto" not in str(avisos[0].message)
    logger.handlers.clear()


def test_proteger_com_chave_boa_nao_avisa(com_chave):
    logger = logging.getLogger("teste.chave_boa")
    logger.handlers.clear()
    saida = io.StringIO()
    logger.addHandler(logging.StreamHandler(saida))
    logger.propagate = False

    with warnings.catch_warnings():
        warnings.simplefilter("error")
        proteger(logger)

    logger.error("CPF %s", "123.456.789-09")
    assert saida.getvalue() == "CPF [CPF:48a522a8]\n"
    logger.handlers.clear()
