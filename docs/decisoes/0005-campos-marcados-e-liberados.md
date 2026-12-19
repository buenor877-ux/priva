# ADR 0005. Campos marcados e liberados

Data: 18/12/2026. Situação: aceita.

## Contexto
O Priva acha CPF, CNPJ, e-mail e telefone pelo formato. Um nome ou um diagnóstico não tem formato, então só se acha pelo **nome do campo** (`nome: Maria Teste`). O contrário também acontece: um número de pedido com 11 dígitos parece CPF e some sem necessidade (ADR 0002).

## Decisão
**Campo** é um nome seguido de `:` ou `=` e do valor: `nome: Maria`, `nome=Maria`, `{'nome': 'Maria'}`, `{"nome": "Maria"}`. Maiúsculas e minúsculas contam como iguais, e o nome tem que ser inteiro (`nome_arquivo` não é `nome`).

**Marcar (RF06):**
- Campos ocultados sem ninguém pedir: `nome`, `nome_completo`, `sobrenome`, `diagnostico`, `diagnóstico`, `agencia`, `agência`, `conta`, `chave_pix`.
- O programador acrescenta outros: `proteger(ocultar_campos=("cartao",))`.
- O valor vira `[OCULTO]`. Entre aspas, vai até a aspa que fecha. Solto, vai até `,` `;` `|`, fim da linha ou `)` `]` `}`. Na dúvida, oculta a mais, nunca a menos.

**Liberar (RF07):**
- `proteger(liberar_campos=("numero_pedido",))`.
- O valor liberado não é procurado nem ocultado. Solto, vale **só uma palavra**: um CPF que vem depois na mesma frase continua sendo ocultado.
- **Liberar vence marcar**, inclusive um campo padrão (`liberar_campos=("nome",)` mostra o nome). Liberar é uma decisão explícita do programador.

**Ordem:** campos marcados primeiro, depois os liberados são guardados, depois a procura do ADR 0004, e por fim os liberados voltam.

## Consequências
- Um nome fora de um campo (`Cliente Maria Teste não encontrada`) **não** é ocultado. O Priva não adivinha nomes em texto livre.
- O valor solto de um campo marcado que tem vírgula (`nome: Silva, Maria`) deixa `Maria` à mostra. Entre aspas não há esse problema.
- `conta` e `nome` podem ocultar o que não é dado pessoal (`nome: relatorio.csv`). A saída é liberar o campo.
- Python e C# usam o mesmo `casos/campos.json`.
- `proteger()` pode ser chamado mais de uma vez no mesmo logger: os campos novos são **somados** aos que já estavam, e uma chamada sem campos não apaga nada. Para tirar um campo liberado, é preciso criar o logger de novo.
