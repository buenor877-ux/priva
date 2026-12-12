# Relatório do Marco 1: Fundação

Concluído em 12/12/2026 (pull request 1).

## O que foi feito
| Item | Onde |
|---|---|
| Repositório público com `.gitignore` e licença MIT | raiz |
| Projeto Python `priva`, sem dependências para quem instala | `python/` |
| Um teste de exemplo (versão do pacote) | `python/tests/` |
| GitHub Actions: Ruff e pytest | `.github/workflows/ci.yml` |
| Análise do SonarCloud | `.github/workflows/sonarcloud.yml` |

## Resultado
- Teste: passou no computador e no GitHub.
- SonarCloud no pull request: 0 problemas novos, 0 pontos de segurança, 100% de cobertura do código novo, 0% de duplicação.

A cobertura de 100% é de um pacote que ainda só tem a versão. Ela não mede a qualidade do que vai ser construído.

## Quem fez o quê
- Claude escreveu os arquivos.
- Leonardo criou o repositório, ligou o SonarCloud, fez os commits, o pull request e o merge.

## O que o Priva ainda não faz
Não oculta nenhum dado.

## Próximo
Marco 2: arquivo de casos de teste e a função do dígito verificador do CPF, escrita pelo Leonardo.
