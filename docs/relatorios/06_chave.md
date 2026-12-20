# Relatório do Marco 6: Código estável com chave

Concluído em 19/12/2026 (branch `marco-6/chave`).

## O que foi feito
| Item | Onde |
|---|---|
| `PRIVA_CHAVE` e código `[CPF:48a522a8]` (RF08) | `python/src/priva/codigo.py` |
| Chave com menos de 32 caracteres é recusada, com aviso | idem, e `proteger()` em `log.py` |
| A chave nunca vai para o log (RNF05) | `python/src/priva/nucleo.py` |
| Cada tipo de dado passa a gerar o código | `cpf.py`, `cnpj.py`, `emails.py`, `telefone.py` |
| Casos de teste compartilhados com o C# | `casos/codigo.json` |
| Decisão registrada | `docs/decisoes/0006-calculo-do-codigo.md` |

## Resultado
- 166 testes passando, 100% de cobertura, Ruff sem avisos.
- Os códigos dos casos foram conferidos com o `openssl`, fora do Python.
- Sem a chave, a saída é igual à do Marco 5.

## Como experimentar
Na pasta do projeto, no PowerShell:
```powershell
$env:PRIVA_CHAVE = py -c "import secrets; print(secrets.token_hex(32))"
```
```powershell
py -m uv run --project python python python/exemplos/cadastro.py
```

## Para estudar
- **HMAC:** é uma "impressão digital" do dado que só quem tem a chave consegue calcular. Sem a chave, não dá para testar CPFs um a um até achar o certo.
- **Padronizar antes:** `123.456.789-09` e `12345678909` precisam virar o mesmo texto antes da conta, senão saem códigos diferentes.
- **A chave é um segredo:** não coloque em código, em arquivo do Git ou em mensagem.

## Quem fez o quê
- Claude escreveu o código, os testes e os documentos.
- Leonardo revisa, faz o commit, o pull request e o merge.

## Próximo
Marco 7: publicar a versão Python. Inclui os problemas conhecidos em `docs/04_marcos.md`.
