# ADR 0007. Regra de contexto e lista de campos

Data: 20/12/2026. Situação: aceita. Completa os ADRs 0004 e 0005.

## Contexto
Dois dados não podem ser reconhecidos só pelo formato: CNPJ com letras, dígito errado e sem pontuação, e telefone fixo sem DDD. A lista de campos marcados só tinha alguns nomes em português.

## Decisão
**A palavra antes do valor decide:**
- `cnpj` antes de 14 caracteres que terminam em 2 números: `[CNPJ]`, mesmo com o dígito errado;
- `telefone`, `tel`, `fone`, `celular` ou `phone` antes de um fixo de 8 números: `[TELEFONE]`.

`contato` ficou de fora: costuma vir antes de datas e outros números.

**A lista de campos cresceu:** mãe e pai, RG, nascimento, endereço, cartão e os nomes em inglês. A lista completa está no [README do pacote](../../python/README.md).

`cliente` ficou de fora: aparece muito em frases como `cliente: tempo esgotado`, que seriam apagadas.

## Consequências
- `name` e `address` são comuns em logs que não falam de pessoas (`logger name: x`). A saída é liberar o campo.
- Na amostra de `python/medicao`, 7 de 40 linhas sem dado pessoal são alteradas; 3 delas pelos campos em inglês.
- Python e C# usam o mesmo `casos/contexto.json`.
