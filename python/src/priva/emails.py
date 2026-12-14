"""Procura e oculta e-mail em um texto (RF04)."""

import re

# antes do @: letras, números e . _ % + -
ANTES_DA_ARROBA = r"[A-Za-z0-9._%+-]+"
# depois do @: um ou mais nomes separados por ponto, terminando em letras (.com, .br)
DEPOIS_DA_ARROBA = r"[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}"

PROCURA_EMAIL = re.compile(rf"{ANTES_DA_ARROBA}@{DEPOIS_DA_ARROBA}")


def ocultar_email(texto: str) -> str:
    """Troca cada e-mail do texto por [EMAIL]."""
    return PROCURA_EMAIL.sub("[EMAIL]", texto)
