"""Campos marcados e liberados (RF06 e RF07).

Um campo é um nome seguido de ``:`` ou ``=`` e do valor, como em ``nome: Maria Teste``,
``nome=Maria`` ou ``{'nome': 'Maria Teste'}`` (ADR 0005).
"""

import re
from functools import lru_cache

OCULTO = "[OCULTO]"

# Campos que o Priva oculta sem ninguém pedir (RF06): nome, diagnóstico e dado bancário.
CAMPOS_OCULTOS_PADRAO = (
    "nome",
    "nome_completo",
    "sobrenome",
    "diagnostico",
    "diagnóstico",
    "agencia",
    "agência",
    "conta",
    "chave_pix",
    # outros dados pessoais
    "nome_mae",
    "nome_pai",
    "rg",
    "data_nascimento",
    "endereco",
    "endereço",
    "cartao",
    "cartão",
    # nomes em inglês
    "name",
    "full_name",
    "first_name",
    "last_name",
    "surname",
    "address",
    "birth_date",
    "diagnosis",
    "card_number",
)

# Marcadores que guardam o lugar de um valor liberado enquanto o núcleo procura dados.
INICIO_DA_RESERVA = "\ue000"
FIM_DA_RESERVA = "\ue001"


def _normalizar(nomes) -> tuple[str, ...]:
    """Nomes em minúsculas, sem repetir e sem vazios, em ordem estável."""
    return tuple(sorted({nome.strip().lower() for nome in nomes if nome.strip()}))


# Valor solto de um campo marcado: vai até , ; | quebra de linha ou fecha ) ] }.
# Pode ocultar a mais, nunca a menos.
VALOR_SOLTO_MARCADO = r"[^\s,;|)\]}][^,;|\r\n)\]}]*"
# Valor solto de um campo liberado: só uma palavra. Dados que vêm depois continuam ocultados.
VALOR_SOLTO_LIBERADO = r"[^\s,;|)\]}]+"


@lru_cache(maxsize=32)
def _procura_campo(nomes: tuple[str, ...], valor_solto: str) -> re.Pattern[str]:
    """Monta a busca por 'nome: valor'. O valor pode vir entre aspas ou solto."""
    alternativas = "|".join(re.escape(nome) for nome in sorted(nomes, key=len, reverse=True))
    return re.compile(
        # o nome do campo inteiro (não pega 'nome_arquivo' nem 'sobrenome' quando só 'nome' vale)
        rf"(?P<prefixo>(?<!\w)(?:{alternativas})[\"']?[ \t]*[:=][ \t]*)"
        # valor entre aspas (aceita \' dentro) ou solto
        r"(?:(?P<aspa>[\"'])(?P<entre_aspas>(?:\\.|(?!(?P=aspa))[^\\])*)(?P=aspa)"
        rf"|(?P<solto>{valor_solto}))",
        re.IGNORECASE,
    )


def ocultar_campos(texto: str, nomes) -> str:
    """Troca o valor de cada campo marcado por [OCULTO] (RF06)."""
    nomes = _normalizar(nomes)
    if not nomes:
        return texto

    def trocar(achado: re.Match[str]) -> str:
        if achado["aspa"]:
            aspa = achado["aspa"]
            return f"{achado['prefixo']}{aspa}{OCULTO}{aspa}"
        valor = achado["solto"]
        # espaços no fim do valor não fazem parte dele
        return f"{achado['prefixo']}{OCULTO}{valor[len(valor.rstrip()) :]}"

    return _procura_campo(nomes, VALOR_SOLTO_MARCADO).sub(trocar, texto)


def reservar_liberados(texto: str, nomes) -> tuple[str, dict[str, str]]:
    """Tira do texto o valor dos campos liberados e deixa um marcador no lugar (RF07).

    Devolve o texto com os marcadores e o que foi guardado, para devolver depois.
    """
    nomes = _normalizar(nomes)
    guardados: dict[str, str] = {}
    if not nomes:
        return texto, guardados

    def reservar(achado: re.Match[str]) -> str:
        marcador = f"{INICIO_DA_RESERVA}{len(guardados)}{FIM_DA_RESERVA}"
        guardados[marcador] = achado.group(0)[len(achado["prefixo"]) :]
        return f"{achado['prefixo']}{marcador}"

    return _procura_campo(nomes, VALOR_SOLTO_LIBERADO).sub(reservar, texto), guardados


def devolver_liberados(texto: str, guardados: dict[str, str]) -> str:
    """Põe de volta os valores guardados por reservar_liberados."""
    for marcador, valor in guardados.items():
        texto = texto.replace(marcador, valor)
    return texto
