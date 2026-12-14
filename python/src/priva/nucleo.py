"""Núcleo do Priva: recebe um texto e devolve o texto com os dados pessoais ocultados."""

from priva.cnpj import ocultar_cnpj
from priva.cpf import ocultar_cpf
from priva.emails import ocultar_email
from priva.telefone import ocultar_telefone

# A ordem importa (ADR 0004): o maior e mais específico vem primeiro,
# para um tipo não cortar um pedaço de outro.
ORDEM = (ocultar_email, ocultar_cnpj, ocultar_cpf, ocultar_telefone)


def ocultar(texto: str) -> str:
    """Oculta e-mail, CNPJ, CPF e telefone, nessa ordem."""
    for ocultar_um_tipo in ORDEM:
        texto = ocultar_um_tipo(texto)
    return texto
