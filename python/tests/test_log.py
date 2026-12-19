"""Testes do encaixe no logging (priva.log): RF09 e RF10."""

import io
import logging

import pytest

import priva.log
from priva.log import FALHA_AO_OCULTAR, FormatadorPriva, proteger


@pytest.fixture
def logger_de_teste(request):
    """Um logger que escreve em memória, para ler o que foi gravado."""
    logger = logging.getLogger(f"teste.{request.node.name}")
    logger.handlers.clear()
    logger.propagate = False
    logger.setLevel(logging.DEBUG)
    saida = io.StringIO()
    logger.addHandler(logging.StreamHandler(saida))
    yield logger, saida
    logger.handlers.clear()


def test_oculta_os_valores_da_mensagem(logger_de_teste):
    logger, saida = logger_de_teste
    proteger(logger)

    logger.error("CPF %s não encontrado", "123.456.789-09")

    assert saida.getvalue() == "CPF [CPF] não encontrado\n"


def test_mantem_o_formato_original(logger_de_teste):
    logger, saida = logger_de_teste
    logger.handlers[0].setFormatter(logging.Formatter("%(levelname)s | %(message)s"))
    proteger(logger)

    logger.warning("Contato maria@exemplo.com")

    assert saida.getvalue() == "WARNING | Contato [EMAIL]\n"


def test_oculta_campos_extras_do_formato(logger_de_teste):
    logger, saida = logger_de_teste
    logger.handlers[0].setFormatter(logging.Formatter("%(cliente)s: %(message)s"))
    proteger(logger)

    logger.info("pedido criado", extra={"cliente": "11.222.333/0001-81"})

    assert saida.getvalue() == "[CNPJ]: pedido criado\n"


def test_oculta_o_texto_do_erro(logger_de_teste):
    """RF09: o texto da exceção também passa pelo Priva."""
    logger, saida = logger_de_teste
    proteger(logger)

    try:
        raise ValueError("CPF 123.456.789-09 já cadastrado")
    except ValueError:
        logger.exception("Falha no cadastro")

    gravado = saida.getvalue()
    assert "ValueError: CPF [CPF] já cadastrado" in gravado
    assert "123.456.789-09" not in gravado


def test_falha_ao_ocultar_nao_grava_o_original(logger_de_teste, monkeypatch):
    """RF10: se o núcleo quebrar, grava o aviso, nunca a frase original."""
    logger, saida = logger_de_teste
    proteger(logger)

    def nucleo_quebrado(texto):
        raise RuntimeError("defeito")

    monkeypatch.setattr(priva.log, "ocultar", nucleo_quebrado)
    logger.error("CPF %s", "123.456.789-09")

    assert saida.getvalue() == f"{FALHA_AO_OCULTAR}\n"


def test_mensagem_mal_montada_nao_grava_o_original(logger_de_teste):
    """RF10: a frase nem chega a ser montada (valor errado para %d)."""
    logger, saida = logger_de_teste
    proteger(logger)

    logger.error("CPF %d", "123.456.789-09")

    assert saida.getvalue() == f"{FALHA_AO_OCULTAR}\n"


def test_proteger_duas_vezes_nao_embrulha_de_novo(logger_de_teste):
    logger, _ = logger_de_teste
    proteger(logger)
    formatador = logger.handlers[0].formatter

    proteger(logger)

    assert logger.handlers[0].formatter is formatador


def test_logger_sem_saida_ganha_uma_protegida():
    logger = logging.getLogger("teste.sem_saida")
    logger.handlers.clear()

    proteger(logger)

    assert isinstance(logger.handlers[0].formatter, FormatadorPriva)
    logger.handlers.clear()


def test_sem_logger_protege_o_principal(monkeypatch):
    principal = logging.getLogger()
    monkeypatch.setattr(principal, "handlers", [logging.StreamHandler(io.StringIO())])

    assert proteger() is principal
    assert isinstance(principal.handlers[0].formatter, FormatadorPriva)


def test_oculta_campo_marcado_no_log(logger_de_teste):
    """RF06: nome some; o resto da frase continua."""
    logger, saida = logger_de_teste
    proteger(logger)

    logger.info("nome: Maria Teste, pedido 7")

    assert saida.getvalue() == "nome: [OCULTO], pedido 7\n"


def test_libera_campo_no_log(logger_de_teste):
    """RF07: o número do pedido continua, o CPF ao lado some."""
    logger, saida = logger_de_teste
    proteger(logger, liberar_campos=("numero_pedido",))

    logger.info("numero_pedido: %s cpf: %s", "12345678901", "123.456.789-09")

    assert saida.getvalue() == "numero_pedido: 12345678901 cpf: [CPF]\n"


def test_campo_extra_marcado_pelo_programador(logger_de_teste):
    logger, saida = logger_de_teste
    proteger(logger, ocultar_campos=("cartao",))

    logger.info("cartao: 4111 1111 1111 1111")

    assert saida.getvalue() == "cartao: [OCULTO]\n"


def test_chamar_proteger_de_novo_soma_os_campos(logger_de_teste):
    """Antes, a segunda chamada era ignorada em silêncio e o campo novo ficava sem efeito."""
    logger, saida = logger_de_teste
    proteger(logger, liberar_campos=("numero_pedido",))
    proteger(logger, ocultar_campos=("cartao",))

    logger.info("numero_pedido: 12345678901 cartao: 4111")

    assert saida.getvalue() == "numero_pedido: 12345678901 cartao: [OCULTO]\n"
    assert isinstance(logger.handlers[0].formatter, FormatadorPriva)


def test_proteger_sem_campos_nao_apaga_o_que_ja_estava(logger_de_teste):
    logger, saida = logger_de_teste
    proteger(logger, liberar_campos=("numero_pedido",))
    proteger(logger)

    logger.info("numero_pedido: 12345678901")

    assert saida.getvalue() == "numero_pedido: 12345678901\n"


def test_o_mesmo_campo_duas_vezes_nao_se_repete(logger_de_teste):
    logger, _ = logger_de_teste
    proteger(logger, ocultar_campos=("cartao",))
    proteger(logger, ocultar_campos=("cartao", "rg"))

    assert logger.handlers[0].formatter.ocultar_campos == ("cartao", "rg")
