"""Liga o Priva ao logging do Python (priva-log).

Uso:
    import logging
    from priva.log import proteger

    logging.basicConfig(filename="sistema.log")
    proteger()
"""

import logging

from priva.nucleo import ocultar

# Gravado no lugar da mensagem quando algo dá errado ao ocultar (RF10).
FALHA_AO_OCULTAR = "[FALHA AO OCULTAR]"


class FormatadorPriva(logging.Formatter):
    """Monta a frase com o formatador original e oculta os dados antes de gravar (ADR 0001)."""

    def __init__(self, formatador_original: logging.Formatter | None = None):
        super().__init__()
        self.formatador_original = formatador_original or logging.Formatter()

    def format(self, record: logging.LogRecord) -> str:
        try:
            # A frase já montada: mensagem, valores e o texto do erro (RF09).
            frase = self.formatador_original.format(record)
            return ocultar(frase)
        except Exception:
            # Qualquer falha: nunca grava a frase original (RF10).
            return FALHA_AO_OCULTAR


def proteger(logger: logging.Logger | None = None) -> logging.Logger:
    """Coloca o Priva em todas as saídas do logger. Sem logger, protege o principal (root).

    Se o logger ainda não tem nenhuma saída, cria uma que escreve no terminal.
    Saídas adicionadas depois desta chamada não ficam protegidas.
    """
    if logger is None:
        logger = logging.getLogger()

    if not logger.handlers:
        logger.addHandler(logging.StreamHandler())

    for saida in logger.handlers:
        if not isinstance(saida.formatter, FormatadorPriva):
            saida.setFormatter(FormatadorPriva(saida.formatter))

    return logger
