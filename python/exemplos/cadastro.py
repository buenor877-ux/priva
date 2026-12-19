"""Programa de exemplo: um cadastro que grava log com dados pessoais e quebra no meio.

Rodar (dentro da pasta python):
    py -m uv run python exemplos/cadastro.py

Depois abra o arquivo cadastro.log: nenhum dado pessoal aparece (nomes viram [OCULTO])
e o número do pedido continua visível, porque foi liberado.
Todos os dados são fictícios.
"""

import logging
import sys

from priva.log import proteger

log = logging.getLogger("cadastro")

CLIENTES = [
    {
        "nome": "Maria Teste",
        "cpf": "123.456.789-09",
        "email": "maria@exemplo.com",
        "numero_pedido": "12345678901",
        "telefone": "(45) 99999-0000",
    },
    {
        "nome": "Loja Exemplo",
        "cnpj": "12.ABC.345/01DE-35",
        "email": "contato@exemplo.com.br",
        "telefone": "(45) 3333-0000",
    },
    # cadastro com defeito: sem e-mail, vai dar erro de verdade
    {"nome": "João Teste", "cpf": "11144477735"},
]


def cadastrar(cliente: dict) -> None:
    documento = cliente.get("cpf") or cliente.get("cnpj")
    log.debug("Recebido do formulário: %s", cliente)
    log.info("Cadastrando documento %s, e-mail %s", documento, cliente["email"])
    log.info("numero_pedido: %s", cliente.get("numero_pedido", "sem pedido"))


def main(caminho_do_log: str = "cadastro.log") -> None:
    logging.basicConfig(
        filename=caminho_do_log,
        filemode="w",
        encoding="utf-8",
        level=logging.DEBUG,
        format="%(asctime)s %(levelname)s %(message)s",
        force=True,
    )
    # o número do pedido não é dado pessoal: liberado (RF07)
    proteger(liberar_campos=("numero_pedido",))

    for cliente in CLIENTES:
        try:
            cadastrar(cliente)
        except KeyError:
            log.exception("Erro ao cadastrar %s", cliente)

    logging.shutdown()


if __name__ == "__main__":
    main(*sys.argv[1:])
