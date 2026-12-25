"""Procura e oculta CNPJ em um texto, inclusive o CNPJ com letras (RF03)."""

import re

from priva.codigo import rotulo

# Os 12 primeiros caracteres podem ser números ou letras maiúsculas.
# Os 2 últimos (dígitos verificadores) são sempre números.
CARACTERE = r"[0-9A-Z]"

# CNPJ com pontos, barra e traço: 11.222.333/0001-81 ou 12.ABC.345/01DE-35
CNPJ_COM_PONTUACAO = (
    rf"{CARACTERE}{{2}}\.{CARACTERE}{{3}}\.{CARACTERE}{{3}}/{CARACTERE}{{4}}-\d{{2}}"
)
# 14 números seguidos: 11222333000181
CATORZE_NUMEROS = r"\d{14}"
# 12 números ou letras e 2 números, sem pontuação: 12ABC34501DE35
CATORZE_COM_LETRAS = rf"{CARACTERE}{{12}}\d{{2}}"

# Não pode haver outra letra ou número colado antes ou depois.
PROCURA_CNPJ = re.compile(
    rf"(?<![0-9A-Za-z])(?:{CNPJ_COM_PONTUACAO}|{CATORZE_NUMEROS}|{CATORZE_COM_LETRAS})"
    r"(?![0-9A-Za-z])"
)


FORMATO_SEM_PONTUACAO = re.compile(CATORZE_COM_LETRAS)

# A palavra "cnpj" logo antes do valor: "CNPJ 12ABC...", "cnpj: ...", "'cnpj': '...'".
CONTEXTO_CNPJ = re.compile(r"(?<![A-Za-z])cnpj[\"']?[ \t]*(?:[:=][ \t]*)?[\"']?$", re.IGNORECASE)

# Os pesos vão de 2 a 9 da direita para a esquerda e recomeçam.
PESOS_PRIMEIRO_DIGITO = (5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2)
PESOS_SEGUNDO_DIGITO = (6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2)


def valor(caractere: str) -> int:
    """Valor de um caractere na conta: código ASCII menos 48. "0" vale 0, "A" vale 17."""
    return ord(caractere) - 48


def calcular_digito(caracteres: str, pesos: tuple[int, ...]) -> int:
    soma = 0
    for caractere, peso in zip(caracteres, pesos, strict=True):
        soma = soma + valor(caractere) * peso

    resto = soma % 11
    if resto < 2:
        return 0
    return 11 - resto


def cnpj_valido(caracteres: str) -> bool:
    """Diz se os 2 últimos dígitos de um CNPJ batem com a conta do dígito verificador.

    Recebe só os 14 caracteres, sem pontos, barra ou traço. Exemplo: "12ABC34501DE35".
    """
    if not FORMATO_SEM_PONTUACAO.fullmatch(caracteres):
        return False

    # Todos os caracteres iguais (11.111.111/1111-11) não são CNPJ.
    if caracteres == caracteres[0] * 14:
        return False

    primeiro_digito = calcular_digito(caracteres[:12], PESOS_PRIMEIRO_DIGITO)
    segundo_digito = calcular_digito(caracteres[:13], PESOS_SEGUNDO_DIGITO)

    return caracteres.endswith(f"{primeiro_digito}{segundo_digito}")


def ocultar_cnpj(texto: str, chave: str | None = None) -> str:
    """Troca cada CNPJ do texto por [CNPJ] (ADR 0004)."""

    def trocar(encontrado: re.Match[str]) -> str:
        trecho = encontrado.group(0)

        # Com pontuação é sempre [CNPJ], mesmo com o dígito errado, como no CPF.
        caracteres = trecho.replace(".", "").replace("/", "").replace("-", "")
        if "." in trecho or cnpj_valido(trecho):
            return rotulo("CNPJ", caracteres, chave)

        # 14 números com o dígito errado: segue a regra dos números (ADR 0002).
        if trecho.isdigit():
            return rotulo("NUMERO", trecho, chave)

        # Com letras e o dígito errado, só oculta se o texto diz que é um CNPJ (ADR 0007).
        inicio = encontrado.start()
        if CONTEXTO_CNPJ.search(encontrado.string, max(0, inicio - 20), inicio):
            return rotulo("CNPJ", trecho, chave)

        # Sem a palavra, é mais provável ser um código qualquer.
        return trecho

    return PROCURA_CNPJ.sub(trocar, texto)
