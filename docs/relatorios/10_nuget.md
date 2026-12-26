# Relatório: preparação do pacote NuGet

Feito em 25/12/2026 (branch `ajuste/pacote-nuget`). **Ainda não publicado.**

## O que foi feito
| Item | Onde |
|---|---|
| Autor, etiquetas, endereço e README dentro dos pacotes `Priva` e `Priva.Serilog` | `csharp/src/*/*.csproj` e `README.md` |
| Publicação pelo GitHub, sem chave guardada | `.github/workflows/publicar-nuget.yml` |

## Testado
- `dotnet pack` gera `Priva.0.1.0.nupkg` e `Priva.Serilog.0.1.0.nupkg`.
- Um projeto novo, fora do repositório, instalou `Priva.Serilog` a partir desses arquivos e gravou `Cadastrando [CPF]`.
- Os nomes `Priva` e `Priva.Serilog` não existiam no nuget.org em 25/12/2026.
- **Não testado:** o workflow só roda no GitHub, com a conta já configurada.

## Publicar (Leonardo faz)
**Publicar não tem volta:** uma versão enviada ao NuGet não pode ser apagada nem enviada de novo, só escondida da busca.

1. Criar a conta em nuget.org (entra com conta Microsoft, de graça) e ativar a verificação em duas etapas.
2. Em nuget.org, no seu nome → **Trusted Publishing** → nova política: Repository Owner `buenor877-ux`, Repository `priva`, Workflow File `publicar-nuget.yml`, Environment `nuget`. Se houver opção de escopo, permitir pacotes **novos**, com o padrão `Priva*`.
3. No GitHub, em Settings → Secrets and variables → Actions → New repository secret: nome `NUGET_USER`, valor = o nome do seu perfil no nuget.org (não o e-mail).
4. No GitHub, aba **Actions → Publicar no NuGet → Run workflow**, na `main`, uma vez só.

A documentação da Microsoft não diz claramente se a política vale para um pacote que ainda não existe. Se o passo 4 falhar, nada é enviado e revemos.

## Quem fez o quê
- Claude escreveu a configuração, os textos e o workflow.
- Leonardo revisa, faz o commit, o pull request, o merge e a publicação.
