# Relatório do Marco 2: Núcleo com CPF

Concluído em 14/12/2026 (branch `marco-2/cpf`).

## O que foi feito
| Item | Onde |
|---|---|
| Arquivo de casos de teste, para Python e C# | `casos/cpf.json` |
| Conta do dígito verificador | `calcular_digito` e `cpf_valido` em `python/src/priva/cpf.py` |
| RF01: CPF com pontos e traço vira `[CPF]` | `ocultar_cpf` |
| RF02: 11 números, seguidos ou com espaços, viram `[CPF]` ou `[NUMERO]` | `ocultar_cpf` |
| Testes que leem os casos | `python/tests/test_cpf.py` |

## Resultado
- 21 testes passando: 10 do dígito verificador, 10 de ocultar, 1 da versão.
- Ruff sem problemas.

## Decisões tomadas
- **Números todos iguais** (`111.111.111-11`): passam na conta, mas a Receita não emite. `cpf_valido` responde que não são válidos. No texto, sem pontos, viram `[NUMERO]`.
- **CPF com espaços**: só no formato `123 456 789 09`. Outras separações ficam para quando aparecer um caso real.
- **Número maior que 11 dígitos** não é cortado: a procura exige que não haja outro número colado antes ou depois.

## Quem fez o quê
- Claude escreveu o arquivo de casos, os testes, `ocultar_cpf` e a versão final de `calcular_digito` e `cpf_valido`.
- A primeira versão da função foi gerada pelo Copilot, no lugar dos comentários do Leonardo. Claude a reescreveu para seguir a conta passo a passo.
- Leonardo comentou o código com as próprias palavras, explicou a conta sem ler (pesos, resto e a regra do resto menor que 2) e escolheu o `endswith` na comparação final.

O planejamento previa que o Leonardo escrevesse a função. Isso não aconteceu: ele a estudou e explicou. Fica registrado para não parecer o contrário.

## O que o Priva ainda não faz
- Não oculta CNPJ, e-mail nem telefone (marco 3).
- Não está ligado ao `logging` (marco 4).

## Próximo
Marco 3: CNPJ (inclusive com letras), e-mail, telefone e testes de alarme falso.
