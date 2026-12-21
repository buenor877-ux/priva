# 03. Arquitetura

## Visão geral

```text
seu programa → log monta a frase → priva-log → priva (núcleo) → arquivo
```

## As peças

| Peça | O que faz | O que não faz |
|---|---|---|
| `priva` (núcleo) | recebe um texto e devolve o texto ocultado | não sabe o que é log |
| `priva-log` | liga o núcleo ao `logging` do Python | não decide o que é dado pessoal |
| `Priva.Serilog` | liga o núcleo em C# ao Serilog (depois do Python) | idem |
| arquivo de casos de teste | entradas e saídas esperadas, usadas por Python e C# | |

`priva-guard` (`priva/guard.py`) confere o código e os arquivos de teste. Usa as mesmas regras do núcleo, mas age nos arquivos e não no log (ADR 0010).

## Tecnologias

| Para quê | Tecnologia |
|---|---|
| Núcleo e encaixe no log | Python e `logging` |
| Testes | pytest (Python), xUnit (C#) |
| Estilo e erros | Ruff |
| Qualidade e segurança | SonarCloud (repositório público) |
| Automação | GitHub Actions |
| Publicação | PyPI |
| Versão C# | C# e Serilog |

Sem banco de dados, tela, API, Docker ou IA: uma biblioteca precisa ser leve. Rust fica para a versão 2.

## Fluxo de uma mensagem
1. O programa pede o log: `logging.error("CPF %s não encontrado", cpf)`.
2. O `logging` monta a frase, incluindo o texto da exceção, se houver.
3. O `priva-log` entrega o texto ao núcleo.
4. O núcleo procura e troca os dados pessoais. Se há chave, gera o código.
5. O texto ocultado é gravado.

Se algo falhar nos passos 3 ou 4, grava `[FALHA AO OCULTAR]`, nunca o original (RF10).

## Decisões
- [0001. Agir na frase já montada](decisoes/0001-agir-na-frase-montada.md)
- [0002. Números com cara de CPF são sempre ocultados](decisoes/0002-regra-dos-numeros.md)
- [0003. Chave em variável de ambiente](decisoes/0003-chave-em-variavel-de-ambiente.md)
- [0004. Ordem da procura e regras do CNPJ e do telefone](decisoes/0004-ordem-da-procura.md)
- [0005. Campos marcados e liberados](decisoes/0005-campos-marcados-e-liberados.md)
- [0006. Como o código estável é calculado](decisoes/0006-calculo-do-codigo.md)
- [0007. Regra de contexto e lista de campos](decisoes/0007-contexto-e-lista-de-campos.md)
- [0008. Não completar a redação da Microsoft](decisoes/0008-redacao-da-microsoft.md)
- [0009. Python e C# dão a mesma saída, com uma diferença conhecida](decisoes/0009-diferencas-entre-python-e-csharp.md)
- [0010. priva-guard: procurar dado pessoal nos arquivos](decisoes/0010-priva-guard.md)

## A decidir durante a construção
- No .NET: completar `Microsoft.Extensions.Compliance.Redaction` ou só integrar ao Serilog.
