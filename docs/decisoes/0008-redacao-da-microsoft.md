# ADR 0008. Não completar a redação da Microsoft; integrar só ao Serilog

Data: 21/12/2026. Situação: aceita.

## Contexto
O .NET tem o pacote `Microsoft.Extensions.Compliance.Redaction`, com redatores como `ErasingRedactor` (apaga) e `HmacRedactor` (HMAC-SHA256). Segundo a [documentação](https://learn.microsoft.com/en-us/dotnet/core/extensions/data-redaction), cada redator é ligado a uma **classificação de dados** (`DataClassification`): o programador marca no código quais valores são sensíveis, e o redator age sobre eles.

O Priva age no **texto final** do log (ADR 0001) e acha dados pelo formato e pelo nome do campo (ADRs 0002, 0004, 0005 e 0007). As duas formas resolvem problemas diferentes:

| | Redação da Microsoft | Priva |
|---|---|---|
| Quem decide o que é sensível | o programador, marcando o valor no código | o formato do dado e o nome do campo |
| CPF dentro de uma mensagem de exceção | não pega, se ninguém marcou | pega (RF09) |
| Código estável (RF08) | `HmacRedactor`, com a configuração da Microsoft | `PRIVA_CHAVE`, igual ao Python (ADR 0006) |

## Decisão
Na versão 1, **não** completar nem depender da redação da Microsoft. O C# oferece o núcleo (`Priva`) e o encaixe no Serilog (`Priva.Serilog`).

## Por quê
- Python e C# precisam dar a mesma saída para os mesmos casos (ADR 0009). Não foi investigado se o `HmacRedactor` consegue gerar o mesmo código do Python; o núcleo do Priva em C# faz essa conta com o mesmo cálculo do ADR 0006.
- O Serilog permite agir no texto final de cada saída, como o Priva faz no `logging` do Python.
- Evita uma dependência a mais em uma biblioteca que quer ser leve.

## Consequências
- Quem usa só `ILogger` com a redação da Microsoft não ganha o Priva. Uma versão futura pode oferecer um `Redactor` que chama `Nucleo.Ocultar`, se aparecer quem precise.
- O Priva só protege saídas que aceitam um `ITextFormatter` (arquivo, console). Saídas que montam o próprio texto, ou enviam dados estruturados a outro serviço, ficam sem proteção.
