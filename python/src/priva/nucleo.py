"""Núcleo do Priva: recebe um texto e devolve o texto com os dados pessoais ocultados."""

from priva.campos import (
    CAMPOS_OCULTOS_PADRAO,
    devolver_liberados,
    ocultar_campos,
    reservar_liberados,
)
from priva.cnpj import ocultar_cnpj
from priva.codigo import ler_chave
from priva.cpf import ocultar_cpf
from priva.emails import ocultar_email
from priva.telefone import ocultar_telefone

# A ordem importa (ADR 0004): o maior e mais específico vem primeiro,
# para um tipo não cortar um pedaço de outro.
ORDEM = (ocultar_email, ocultar_cnpj, ocultar_cpf, ocultar_telefone)


def ocultar(texto: str, ocultar_campos_extra=(), liberar_campos=()) -> str:
    """Oculta campos marcados, e-mail, CNPJ, CPF e telefone (ADR 0004 e 0005).

    Com PRIVA_CHAVE no ambiente, e-mail, CNPJ, CPF e telefone ganham um código (ADR 0006).

    ocultar_campos_extra: nomes de campos a ocultar além dos padrões (RF06).
    liberar_campos: nomes de campos cujo valor não é procurado nem ocultado (RF07).
    """
    chave = ler_chave()
    if chave:
        texto = texto.replace(chave, "[CHAVE]")  # a chave nunca vai para o log (RNF05)

    liberados = {nome.strip().lower() for nome in liberar_campos}
    marcados = [
        nome
        for nome in (*CAMPOS_OCULTOS_PADRAO, *ocultar_campos_extra)
        if nome.strip().lower() not in liberados  # liberar vence (ADR 0005)
    ]

    texto = ocultar_campos(texto, marcados)
    texto, guardados = reservar_liberados(texto, liberados)
    for ocultar_um_tipo in ORDEM:
        texto = ocultar_um_tipo(texto, chave)
    return devolver_liberados(texto, guardados)
