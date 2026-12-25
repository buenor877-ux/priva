# Relatório do Marco 9: priva-guard

Concluído em 21/12/2026 (branch `marco-9/guard`).

## O que foi feito
| Item | Onde |
|---|---|
| Procura CPF, CNPJ, e-mail e telefone nos arquivos | `python/src/priva/guard.py` |
| Comando `priva-guard` | `python/pyproject.toml` (`[project.scripts]`) |
| Pre-commit do Git (`--instalar-hook`) | `priva-guard --instalar-hook` |
| Passo no GitHub Actions | `.github/workflows/ci.yml` |
| Lista de pastas com dado de mentira | `.priva-guard` |
| Testes | `python/tests/test_guard.py` |
| Decisão | ADR 0010 |

## Resultado
- **Critério do marco:** o teste `test_hook_barra_o_commit_com_cpf` instala o hook em um repositório Git de mentira, tenta commitar um CPF em um arquivo de teste e o `git commit` é **barrado**. Trocando o CPF por texto comum, o commit passa.
- Python: 212 testes passando, Ruff limpo.
- O guard não mostra o dado achado: o teste confere que o CPF não aparece na saída.
- Rodando no próprio repositório: sem achados, porque as pastas de exemplo estão em `.priva-guard`.

## Como usar
```powershell
priva-guard --instalar-hook
```
```powershell
priva-guard
```
Fora de um ambiente instalado: `py -m uv run --project python priva-guard`.

## Para estudar
- **Reaproveitar o núcleo:** o guard chama as mesmas funções `ocultar_cpf`, `ocultar_cnpj` etc. e vê se apareceu `[CPF]`. Uma regra nova no núcleo vale para o guard sem mexer nele.
- **`--staged` lê o índice do Git** (`git show :arquivo`), não o arquivo do disco. Assim se confere o que realmente vai para o commit.
- **Código de saída:** o Git e o CI só olham se o programa terminou com 0 ou outro número. Esse é o "barrar".

## Limites
- Só texto, linha por linha; não olha o histórico do Git.
- `git commit --no-verify` pula o hook; o CI é a barreira final.
- O hook grava o caminho do Python que o instalou.
- **Não testado:** o passo novo no GitHub Actions só roda quando o PR for aberto; o hook foi testado no Windows, não no Linux/macOS.
- Só existe para Python; o C# não tem comando próprio.

## Quem fez o quê
- Claude escreveu o código, os testes e os documentos.
- Leonardo revisa, faz o commit, o pull request e o merge.

## Próximo
Todos os marcos do plano foram feitos. O pacote Python (com o `priva-guard`) foi publicado no PyPI em 25/12/2026. Falta o NuGet.
