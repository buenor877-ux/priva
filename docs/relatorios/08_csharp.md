# Relatório do Marco 8: C# e Serilog

Concluído em 21/12/2026 (branch `marco-8/csharp`).

## O que foi feito
| Item | Onde |
|---|---|
| Núcleo em C#: CPF, CNPJ, e-mail, telefone, campos, contexto e código | `csharp/src/Priva/` |
| `Priva.Serilog`: `PrivaTextFormatter` | `csharp/src/Priva.Serilog/` |
| Testes (xUnit) nos mesmos arquivos de `casos/` | `csharp/tests/Priva.Tests/` |
| Programa de exemplo com um erro de verdade | `csharp/exemplos/Cadastro/` |
| Job de C# no GitHub Actions | `.github/workflows/ci.yml` |
| Decisões | ADR 0008 (redação da Microsoft) e ADR 0009 (diferenças) |

## Resultado
- 169 testes em C# passando; os 184 do Python continuam passando.
- **Mesma saída nos dois:** nos casos de `casos/*.json` e em cerca de 88 mil textos aleatórios, com e sem a chave. Uma diferença real apareceu (`²` antes de um nome de campo) e foi corrigida. Resta uma conhecida (ADR 0009).
- O log do exemplo em C#:
  ```text
  INF Cadastrando documento [CPF], e-mail [EMAIL]
  INF numero_pedido: 12345678901
  ERR Erro ao cadastrar nome: [OCULTO], cpf: [CPF]
  System.Collections.Generic.KeyNotFoundException: The given key 'email' was not present...
  ```

## Como rodar
```powershell
dotnet test csharp/Priva.sln
```
```powershell
dotnet run --project csharp/exemplos/Cadastro
```

## Para estudar
- **Mesmos casos, duas linguagens:** os testes em C# leem a pasta `casos/` do repositório. Mudou uma regra? Mude o caso primeiro.
- **`ITextFormatter`:** é o ponto do Serilog onde o texto do log é montado. O Priva embrulha o formatador original, como o `FormatadorPriva` faz no `logging` do Python.
- **Regex em duas linguagens:** parecem iguais, mas `\w` e `\d` têm pequenas diferenças. Por isso a comparação com textos aleatórios.

## Limites
- Só protege saídas do Serilog que aceitam um formatador (ADR 0008).
- O pacote NuGet não foi publicado. O SonarCloud passou a analisar o C# depois deste marco (`.github/workflows/sonarcloud.yml`).
- O aviso de chave curta vai para o erro padrão (`Console.Error`), não para o log.

## Quem fez o quê
- Claude escreveu o código, os testes e os documentos.
- Leonardo revisa, faz o commit, o pull request e o merge.

## Próximo
Marco 9: `priva-guard`, que procura dado pessoal no código e nos arquivos de teste.
