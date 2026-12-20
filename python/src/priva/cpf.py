"""Procura e oculta CPF em um texto (RF01 e RF02)."""

import re

from priva.codigo import rotulo

# CPF escrito com pontos e traço: 123.456.789-09
CPF_COM_PONTOS = r"\d{3}\.\d{3}\.\d{3}-\d{2}"
# 11 números seguidos: 12345678909
ONZE_NUMEROS = r"\d{11}"
# 11 números separados por espaços: 123 456 789 09
ONZE_NUMEROS_COM_ESPACOS = r"\d{3} \d{3} \d{3} \d{2}"

# (?<!\d) e (?!\d): não pode haver outro número colado antes ou depois,
# para não cortar um pedaço de um número maior.
PROCURA_CPF = re.compile(
    rf"(?<!\d)(?:{CPF_COM_PONTOS}|{ONZE_NUMEROS}|{ONZE_NUMEROS_COM_ESPACOS})(?!\d)"
)


# essa função calcula o dígito verificador de um CPF, dado os 9 ou 10 primeiros números.
def calcular_digito(numeros: str, peso_inicial: int) -> int:
    soma = 0
    peso = peso_inicial
    # percorre cada número do CPF, multiplicando pelo peso correspondente e somando.
    for numero in numeros:
        soma = soma + int(numero) * peso
        peso = peso - 1

    resto = soma % 11
    if resto < 2:  # Se o resto da divisão for menor que 2, o dígito verificador é 0.
        return 0
    return 11 - resto


# essa função valida se os 2 últimos dígitos de um CPF batem com a conta do dígito verificador.
def cpf_valido(numeros: str) -> bool:
    """Diz se os 2 últimos dígitos de um CPF batem com a conta do dígito verificador.

    Recebe só os 11 números, sem pontos, traço ou espaços. Exemplo: "12345678909".
    """
    if len(numeros) != 11 or not numeros.isdigit():
        return False

    # Todos os números iguais (111.111.111-11) passam na conta, mas não são CPF.
    if numeros == numeros[0] * 11:
        return False

    primeiro_digito = calcular_digito(numeros[:9], 10)
    segundo_digito = calcular_digito(numeros[:10], 11)

    # retorna True se os dígitos baterem, False caso contrário.
    return numeros.endswith(f"{primeiro_digito}{segundo_digito}")


# Oculta todos os CPFs encontrados no texto, trocando por [CPF] ou [NUMERO].
def ocultar_cpf(texto: str, chave: str | None = None) -> str:
    """Troca cada CPF do texto por [CPF], ou por [NUMERO] quando o dígito não bate."""

    def trocar(encontrado: re.Match[str]) -> str:
        trecho = encontrado.group(0)

        # Com pontos e traço é sempre [CPF], mesmo com o dígito errado (ADR 0002).
        numeros = trecho.replace(".", "").replace("-", "").replace(" ", "")
        if "." in trecho:
            return rotulo("CPF", numeros, chave)

        if cpf_valido(numeros):  # checa se o dígito verificador bate, mesmo sem pontos e traço.
            return rotulo("CPF", numeros, chave)
        return rotulo("NUMERO", numeros, chave)

    # Substitui cada ocorrência de CPF pelo resultado da função trocar.
    return PROCURA_CPF.sub(trocar, texto)
