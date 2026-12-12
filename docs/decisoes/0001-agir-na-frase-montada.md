# ADR 0001. O Priva age na frase já montada

Data: 12/12/2026. Situação: aceita.

## Contexto
O sistema de log guarda a frase e os valores separados, e só escreve o texto do erro (exceção) no final.

## Decisão
O Priva recebe o texto final, depois de montado e antes de ser gravado.

## Consequências
- Os valores preenchidos na frase e o texto das exceções passam pelo Priva (RF09).
- O núcleo (`priva`) só recebe e devolve texto, sem conhecer o sistema de log. O encaixe fica no `priva-log`.
- Precisa estar ligado em todas as saídas de log. Uma saída sem o Priva vaza.
