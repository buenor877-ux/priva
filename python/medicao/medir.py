"""Mede o custo do Priva: lentidão (RNF03) e alterações em linhas sem dado pessoal.

Rodar (dentro da pasta python):
    py -m uv run python medicao/medir.py

A amostra foi escrita para este projeto e é pequena: a taxa de alterações serve para achar
problemas e comparar versões, não para prever o que vai acontecer em um sistema real.
"""

import platform
import timeit
from pathlib import Path

from priva.nucleo import ocultar

AMOSTRA = Path(__file__).with_name("amostra_sem_dados.txt")

MENSAGENS = {
    "sem dado": "Pedido 1042 enviado em 15 ms",
    "com CPF e e-mail": "Cadastro do CPF 123.456.789-09, e-mail maria@exemplo.com",
    "erro longo (2 mil caracteres)": "linha do traceback sem dado nenhum " * 57,
}


def microssegundos(mensagem: str, repeticoes: int = 2000) -> float:
    """Melhor de 5 rodadas, em microssegundos por mensagem."""
    tempos = timeit.repeat(lambda: ocultar(mensagem), number=repeticoes, repeat=5)
    return min(tempos) / repeticoes * 1_000_000


def main() -> None:
    print(f"Python {platform.python_version()} em {platform.system()} {platform.release()}")
    print("\nTempo para ocultar uma mensagem:")
    for nome, mensagem in MENSAGENS.items():
        print(f"  {nome}: {microssegundos(mensagem):.0f} µs")

    linhas = AMOSTRA.read_text(encoding="utf-8").splitlines()
    alteradas = [(linha, ocultar(linha)) for linha in linhas if ocultar(linha) != linha]
    taxa = 100 * len(alteradas) / len(linhas)
    print(f"\nLinhas sem dado pessoal alteradas: {len(alteradas)} de {len(linhas)} ({taxa:.0f}%)")
    for antes, depois in alteradas:
        print(f"  {antes}  ->  {depois}")


if __name__ == "__main__":
    main()
