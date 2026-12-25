# ADR 0009. Python e C# dão a mesma saída, com uma diferença conhecida

Data: 21/12/2026. Situação: aceita.

## Contexto
O marco 8 pede que Python e C# deem a mesma saída para todos os casos, com a mesma chave. As duas linguagens têm motores de expressões regulares parecidos, mas não idênticos.

## Decisão
- Os dois rodam os mesmos arquivos de `casos/` (CPF, CNPJ, e-mail, telefone, geral, campos, contexto e código).
- Onde os motores divergem, o C# foi ajustado para seguir o Python. Exemplo: "letra de palavra" antes do nome do campo é `[\p{L}\p{N}_]` em C#, porque o `\w` do .NET não inclui `²`, e o do Python inclui.
- A chave tem tamanho medido em caracteres, não em unidades UTF-16, como no Python.

## Conferência feita
Cerca de 88 mil textos aleatórios (com CPF, CNPJ, e-mail, telefone, nomes de campos, aspas e caracteres incomuns) passaram pelos dois, com e sem chave. **Nenhuma diferença**, exceto a abaixo.

## Diferença conhecida
Dígitos fora do plano básico do Unicode (como `𝟎`, U+1D7CE) contam como número no `\d` do Python e não no do .NET. Não afeta números brasileiros normais. Não vale a pena corrigir.

## Tempo limite só no C#
Cada expressão regular do C# tem 2 segundos de limite (apontamento S6444 do SonarCloud), para um texto feito de propósito não travar o programa. Ao estourar, o `Priva.Serilog` grava `[FALHA AO OCULTAR]` no lugar da mensagem, e quem chama `Nucleo.Ocultar` direto recebe `RegexMatchTimeoutException`. O `re` do Python não tem essa opção.

## Consequências
- Qualquer mudança de regra entra primeiro nos arquivos de `casos/` e passa nos dois.
- A comparação aleatória não está no CI. Vale refazê-la quando uma regra de busca mudar.
