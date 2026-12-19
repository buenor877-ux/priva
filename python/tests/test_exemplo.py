"""Marco 4 pronto quando: o programa de exemplo grava o log sem nenhum dado, com um erro no meio."""

import importlib.util
import logging
from pathlib import Path

EXEMPLO = Path(__file__).resolve().parents[1] / "exemplos" / "cadastro.py"

DADOS_DO_EXEMPLO = [
    "Maria Teste",
    "João Teste",
    "Loja Exemplo",
    "123.456.789-09",
    "11144477735",
    "12.ABC.345/01DE-35",
    "maria@exemplo.com",
    "contato@exemplo.com.br",
    "(45) 99999-0000",
    "(45) 3333-0000",
]


def test_exemplo_grava_log_sem_dados(tmp_path, monkeypatch):
    principal = logging.getLogger()
    monkeypatch.setattr(principal, "handlers", [])
    monkeypatch.setattr(principal, "level", principal.level)

    especificacao = importlib.util.spec_from_file_location("cadastro", EXEMPLO)
    cadastro = importlib.util.module_from_spec(especificacao)
    especificacao.loader.exec_module(cadastro)

    arquivo = tmp_path / "cadastro.log"
    cadastro.main(str(arquivo))
    for saida in principal.handlers:
        saida.close()

    gravado = arquivo.read_text(encoding="utf-8")
    assert "KeyError" in gravado, "o erro de verdade precisa aparecer no log"
    assert "[CPF]" in gravado
    assert "'nome': '[OCULTO]'" in gravado
    assert "numero_pedido: 12345678901" in gravado, "campo liberado continua (RF07)"
    for dado in DADOS_DO_EXEMPLO:
        assert dado not in gravado
