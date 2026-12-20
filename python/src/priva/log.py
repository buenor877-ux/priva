"""Liga o Priva ao logging do Python (priva-log).

Uso:
    import logging
    from priva.log import proteger

    logging.basicConfig(filename="sistema.log")
    proteger()
"""

import logging

from priva.codigo import avisar_se_chave_curta
from priva.nucleo import ocultar

# Gravado no lugar da mensagem quando algo dá errado ao ocultar (RF10).
FALHA_AO_OCULTAR = "[FALHA AO OCULTAR]"


class FormatadorPriva(logging.Formatter):
    """Monta a frase com o formatador original e oculta os dados antes de gravar (ADR 0001)."""

    def __init__(
        self,
        formatador_original: logging.Formatter | None = None,
        ocultar_campos: tuple[str, ...] = (),
        liberar_campos: tuple[str, ...] = (),
    ):
        super().__init__()
        self.formatador_original = formatador_original or logging.Formatter()
        self.ocultar_campos = tuple(ocultar_campos)
        self.liberar_campos = tuple(liberar_campos)

    def somar_campos(
        self, ocultar_campos: tuple[str, ...] = (), liberar_campos: tuple[str, ...] = ()
    ) -> None:
        """Acrescenta campos a este formatador, sem repetir e sem tirar os que já estavam."""
        self.ocultar_campos = tuple(dict.fromkeys((*self.ocultar_campos, *ocultar_campos)))
        self.liberar_campos = tuple(dict.fromkeys((*self.liberar_campos, *liberar_campos)))

    def format(self, record: logging.LogRecord) -> str:
        try:
            # A frase já montada: mensagem, valores e o texto do erro (RF09).
            frase = self.formatador_original.format(record)
            return ocultar(frase, self.ocultar_campos, self.liberar_campos)
        except Exception:
            # Qualquer falha: nunca grava a frase original (RF10).
            return FALHA_AO_OCULTAR


def proteger(
    logger: logging.Logger | None = None,
    *,
    ocultar_campos: tuple[str, ...] = (),
    liberar_campos: tuple[str, ...] = (),
) -> logging.Logger:
    """Coloca o Priva em todas as saídas do logger. Sem logger, protege o principal (root).

    ocultar_campos: campos a ocultar além dos padrões, como ``("cartao",)`` (RF06).
    liberar_campos: campos que não devem ser ocultados, como ``("numero_pedido",)`` (RF07).

    Se o logger ainda não tem nenhuma saída, cria uma que escreve no terminal.
    Saídas adicionadas depois desta chamada não ficam protegidas.

    Pode ser chamada de novo: as saídas já protegidas recebem os campos novos, somados aos
    que já tinham (ADR 0005). Uma chamada sem campos nunca apaga o que já foi configurado.
    """
    avisar_se_chave_curta()

    if logger is None:
        logger = logging.getLogger()

    if not logger.handlers:
        logger.addHandler(logging.StreamHandler())

    for saida in logger.handlers:
        if isinstance(saida.formatter, FormatadorPriva):
            saida.formatter.somar_campos(ocultar_campos, liberar_campos)
        else:
            saida.setFormatter(FormatadorPriva(saida.formatter, ocultar_campos, liberar_campos))

    return logger
