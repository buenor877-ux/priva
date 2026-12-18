# Relatório do Marco 4: Encaixe no log do Python

Concluído em 14/12/2026 (branch `marco-4/log`).

## O que foi feito
| Item | Onde |
|---|---|
| `proteger()`: liga o Priva a todas as saídas de um logger | `python/src/priva/log.py` |
| `FormatadorPriva`: monta a frase e oculta antes de gravar | `python/src/priva/log.py` |
| Texto da exceção ocultado (RF09) | idem |
| Falha interna grava `[FALHA AO OCULTAR]` (RF10) | idem |
| Programa de exemplo com um erro de verdade | `python/exemplos/cadastro.py` |

## Resultado
- 110 testes passando, 100% de cobertura.
- O log do exemplo sai assim:
  ```text
  INFO Cadastrando documento [CPF], e-mail [EMAIL]
  ERROR Erro ao cadastrar {'nome': 'João Teste', 'cpf': '[CPF]'}
  KeyError: 'email'
  ```
- O nome ainda aparece. Ocultar nome é o marco 5 (campo marcado).

## Para estudar
- **Como o log funciona:** o `logger` cria um registro, cada saída (`handler`) usa um **formatador** para montar o texto, e então grava.
- **Onde o Priva entra:** ele troca o formatador de cada saída por um que monta o texto com o formatador antigo e passa o resultado por `ocultar` (ADR 0001).
- **`try / except Exception`:** se qualquer coisa quebrar, devolve o aviso e nunca o texto original.
- **Limite:** uma saída adicionada **depois** do `proteger()` fica sem proteção.

## Quem fez o quê
- Claude escreveu o código, os testes e os documentos.
- Leonardo revisa, faz o commit, o pull request e o merge.

## Próximo
Marco 5: ocultar campo marcado (RF06) e liberar campo (RF07).
