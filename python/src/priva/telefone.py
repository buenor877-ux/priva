"""Procura e oculta telefone em um texto (RF05)."""

import re

# +55 opcional, com ou sem espaço depois
PAIS = r"(?:\+55\s?)?"
# DDD entre parênteses, com ou sem espaço depois, ou 2 números e um espaço
DDD = r"(?:\(\d{2}\)\s?|\d{2}\s)"
# celular: começa com 9 e tem 9 números; fixo: começa com 2 a 5 e tem 8 números
NUMERO = r"(?:9\d{4}-?\d{4}|[2-5]\d{3}-?\d{4})"
# sem DDD, só o celular com traço, para não confundir com outros números
CELULAR_SEM_DDD = r"9\d{4}-\d{4}"

PROCURA_TELEFONE = re.compile(rf"(?<![\d+])(?:{PAIS}{DDD}{NUMERO}|{CELULAR_SEM_DDD})(?!\d)")


def ocultar_telefone(texto: str) -> str:
    """Troca cada telefone do texto por [TELEFONE]."""
    return PROCURA_TELEFONE.sub("[TELEFONE]", texto)
