# Relatório do Marco 3: Os outros dados

Concluído em 14/12/2026 (branch `marco-3/outros-dados`).

## O que foi feito
| Item | Onde |
|---|---|
| CNPJ, inclusive com letras (RF03) | `python/src/priva/cnpj.py` |
| E-mail (RF04) | `python/src/priva/emails.py` |
| Telefone (RF05) | `python/src/priva/telefone.py` |
| `ocultar`: junta tudo, na ordem certa | `python/src/priva/nucleo.py` |
| Casos de teste | `casos/cnpj.json`, `email.json`, `telefone.json`, `geral.json` |
| Ordem da procura e regras | [ADR 0004](../decisoes/0004-ordem-da-procura.md) |

## Resultado
- 100 testes passando, 100% de cobertura.
- 12 textos comuns (data, dinheiro, IP, versão, `@menção`...) continuam iguais.

## Para estudar
- **CNPJ com letras:** cada caractere vale o código ASCII menos 48 (`ord("A") - 48` = 17). Os pesos vão de 2 a 9 e recomeçam. O resto da conta é igual ao CPF.
- **Ordem:** e-mail antes de CPF, senão `12345678909@exemplo.com` viraria `[CPF]@exemplo.com`.
- **Expressão regular (`re`):** `\d` é um número, `{3}` é "3 vezes", `?` é "opcional", `(?<!\d)` é "sem número antes".

## Quem fez o quê
- Claude escreveu o código, os testes e os documentos.
- Leonardo revisa, faz o commit, o pull request e o merge.

## Próximo
Marco 4: ligar o núcleo ao `logging` do Python.
