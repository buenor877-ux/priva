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

`priva-guard` (conferir o código e os arquivos de teste) vem depois do `priva-log`.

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

## A decidir durante a construção
- Como o programador marca um campo sensível (RF06) e libera um campo (RF07).
- Em que ordem o núcleo procura cada tipo (CNPJ, CPF, telefone, e-mail), para um não cortar o outro.
- Tamanho do código estável: curto demais faz dois CPFs terem o mesmo código.
- No .NET: completar `Microsoft.Extensions.Compliance.Redaction` ou só integrar ao Serilog.
