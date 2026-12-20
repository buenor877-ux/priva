"""Código estável (RF08): com a chave secreta, o mesmo dado vira sempre o mesmo código.

A chave vem da variável de ambiente PRIVA_CHAVE (ADR 0003). O cálculo está no ADR 0006.
"""

import hashlib
import hmac
import os
import warnings

VARIAVEL_DA_CHAVE = "PRIVA_CHAVE"
# Chave menor que isto é recusada: seria fácil de adivinhar.
TAMANHO_MINIMO_DA_CHAVE = 32
# Quantos caracteres do cálculo aparecem no log.
TAMANHO_DO_CODIGO = 8


def ler_chave() -> str | None:
    """Devolve a chave do ambiente, ou None se não há chave ou se ela é curta demais."""
    chave = os.environ.get(VARIAVEL_DA_CHAVE, "").strip()
    if len(chave) < TAMANHO_MINIMO_DA_CHAVE:
        return None
    return chave


def avisar_se_chave_curta() -> None:
    """Avisa quando há uma chave, mas ela foi recusada. O aviso nunca mostra a chave."""
    chave = os.environ.get(VARIAVEL_DA_CHAVE, "").strip()
    if chave and len(chave) < TAMANHO_MINIMO_DA_CHAVE:
        warnings.warn(
            f"Priva: {VARIAVEL_DA_CHAVE} tem menos de {TAMANHO_MINIMO_DA_CHAVE} caracteres "
            "e foi ignorada. Os dados continuam ocultados, sem código.",
            stacklevel=3,
        )


def rotulo(tipo: str, dado: str, chave: str | None) -> str:
    """Texto que entra no lugar do dado: [CPF] sem chave, [CPF:1a2b3c4d] com chave.

    dado já deve vir padronizado (sem pontuação), para o mesmo CPF dar sempre o mesmo código.
    O tipo entra na conta: um telefone e um CPF com os mesmos números têm códigos diferentes.
    """
    if not chave:
        return f"[{tipo}]"
    conta = hmac.new(chave.encode("utf-8"), f"{tipo}:{dado}".encode(), hashlib.sha256)
    return f"[{tipo}:{conta.hexdigest()[:TAMANHO_DO_CODIGO]}]"
