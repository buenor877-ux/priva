# Priva

Oculta dados pessoais brasileiros (CPF, CNPJ, e-mail, telefone e campos como `nome`) **antes que sejam gravados nos logs**.

## O problema
Programas gravam logs para investigar erros, e neles acabam indo CPF, e-mail e nome de clientes. Esses arquivos são copiados, enviados para outros serviços e guardados por meses. O Priva troca o dado antes da gravação.

```text
Antes:  Erro no cadastro do CPF 123.456.789-09
Depois: Erro no cadastro do CPF [CPF]
```

## Instalação
Precisa de Python 3.12 ou mais novo. O Priva ainda não está no PyPI; instale direto do GitHub (precisa do Git):

```powershell
py -m pip install "git+https://github.com/buenor877-ux/priva#subdirectory=python"
```

## Primeiro log
```python
import logging
from priva.log import proteger

logging.basicConfig(filename="sistema.log")
proteger()  # depois de configurar o log

logging.error("CPF %s não encontrado", "123.456.789-09")
# grava: CPF [CPF] não encontrado
```

Saídas de log adicionadas **depois** do `proteger()` ficam sem proteção.

## Campos ocultados pelo nome
O valor vira `[OCULTO]` quando vem depois de um destes nomes e de `:` ou `=`:

| Grupo | Campos |
|---|---|
| Nome | `nome`, `nome_completo`, `sobrenome`, `nome_mae`, `nome_pai`, `full_name`, `first_name`, `last_name`, `surname` |
| Documento e nascimento | `rg`, `data_nascimento`, `birth_date` |
| Endereço | `endereco`, `endereço` |
| Saúde | `diagnostico`, `diagnóstico`, `diagnosis` |
| Banco | `agencia`, `agência`, `conta`, `chave_pix`, `cartao`, `cartão`, `card_number` |

**Só esses.** Um campo com outro nome (por exemplo `cliente`) não é ocultado. `name` e `address` ficam de fora de propósito, porque são comuns em logs que não falam de pessoas: em um programa em inglês, marque-os com `ocultar_campos=("name", "address")`.

Para marcar outro campo ou liberar um destes:

```python
proteger(ocultar_campos=("cliente",), liberar_campos=("conta", "numero_pedido"))
```

## Código estável (opcional)
Com a variável de ambiente `PRIVA_CHAVE` (32 caracteres ou mais), o mesmo dado vira sempre o mesmo código, como `[CPF:48a522a8]`. Sem ela, sai só `[CPF]`. A chave é um segredo: quem a tem consegue testar CPFs e descobrir qual gerou cada código.

```powershell
py -c "import secrets; print(secrets.token_hex(32))"
```

## Limites
- **Não garante que uma empresa cumpre a LGPD.** Ajuda a reduzir o risco.
- Não encontra nome ou diagnóstico em texto livre (`Cliente Maria não encontrada`).
- Valor sem aspas e com vírgula deixa o resto à mostra (`nome: Silva, Maria`).
- Campo que contém outra estrutura (`endereco: {'rua': ..., 'numero': ...}`) só é ocultado até a primeira vírgula.
- Oculta a mais de propósito: `nome: relatorio.csv` e qualquer 11 números seguidos também somem.
- CNPJ com letras e dígito errado, e telefone fixo sem DDD, só são ocultados com a palavra antes (`cnpj`, `telefone`, `tel`, `fone`, `celular`, `phone`).
- O mesmo telefone sem DDD, ou só com números, ganha um código diferente.

## Lentidão
Medida em um computador com Windows 11 e Python 3.14.7: cerca de 30 a 40 microssegundos por mensagem curta, e 0,7 milissegundo em uma mensagem de 2 mil caracteres. Em outro computador o número muda.

## Licença
[MIT](https://github.com/buenor877-ux/priva/blob/main/LICENSE)
