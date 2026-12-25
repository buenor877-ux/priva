"""Procura e oculta telefone em um texto (RF05)."""

import re

from priva.codigo import rotulo

# +55 opcional, com ou sem espaço depois
PAIS = r"(?:\+55\s?)?"
# DDD entre parênteses, com ou sem espaço depois, ou 2 números e um espaço
DDD = r"(?:\(\d{2}\)\s?|\d{2}\s)"
# celular: começa com 9 e tem 9 números; fixo: começa com 2 a 5 e tem 8 números
NUMERO = r"(?:9\d{4}-?\d{4}|[2-5]\d{3}-?\d{4})"
# sem DDD, só o celular com traço, para não confundir com outros números
CELULAR_SEM_DDD = r"9\d{4}-\d{4}"

PROCURA_TELEFONE = re.compile(rf"(?<![\d+])(?:{PAIS}{DDD}{NUMERO}|{CELULAR_SEM_DDD})(?!\d)")

# Fixo sem DDD parece qualquer número: só é ocultado logo depois de uma destas palavras (ADR 0007).
PROCURA_FIXO_COM_CONTEXTO = re.compile(
    r"(?P<antes>(?<![A-Za-z])(?:telefone|tel|fone|celular|phone)"
    r"[\"']?\.?[ \t]*(?:[:=][ \t]*)?[\"']?)"
    r"(?P<fixo>[2-5]\d{3}-?\d{4})(?![\d-])",
    re.IGNORECASE,
)


def so_numeros_sem_pais(telefone: str) -> str:
    """ "(45) 99999-0000" e "+55 45 99999-0000" viram "45999990000"."""
    numeros = "".join(c for c in telefone if c.isdigit())
    # 12 ou 13 números começando com 55 trazem o código do país (55 também é um DDD)
    if len(numeros) in (12, 13) and numeros.startswith("55"):
        return numeros[2:]
    return numeros


def ocultar_telefone(texto: str, chave: str | None = None) -> str:
    """Troca cada telefone do texto por [TELEFONE]."""
    texto = PROCURA_TELEFONE.sub(
        lambda achado: rotulo("TELEFONE", so_numeros_sem_pais(achado[0]), chave), texto
    )
    return PROCURA_FIXO_COM_CONTEXTO.sub(
        lambda achado: (
            achado["antes"] + rotulo("TELEFONE", so_numeros_sem_pais(achado["fixo"]), chave)
        ),
        texto,
    )
