# ADR 0006. Como o código estável é calculado

Data: 19/12/2026. Situação: aceita.

## Contexto
O RF08 pede que o mesmo dado vire sempre o mesmo código, para investigar erros sem ver o dado. O ADR 0003 já decidiu que a chave vem de `PRIVA_CHAVE`. Faltava decidir o cálculo e os tamanhos.

## Decisão
- **Cálculo:** HMAC-SHA256 do texto `TIPO:dado` (chave e texto em UTF-8), primeiros **8** caracteres em hexadecimal minúsculo: `[CPF:48a522a8]`.
- **Dado padronizado antes da conta:** CPF, CNPJ e número sem pontuação nem espaços; e-mail em minúsculas; telefone só com números e sem o `+55`.
- **Chave:** pelo menos **32** caracteres. Espaços nas pontas são ignorados.
- **Quem ganha código:** `CPF`, `CNPJ`, `EMAIL`, `TELEFONE` e `NUMERO`. Campo marcado continua `[OCULTO]`: nome e diagnóstico têm poucas opções e não precisam ser ligados entre si.
- **A chave no log:** se ela aparecer em uma mensagem, vira `[CHAVE]` (RNF05).

## Por que 8 caracteres
Com 4 (o exemplo do planejamento) há só 65 mil códigos, e com cerca de 300 dados diferentes já é provável que dois saiam iguais. Com 8 são 4 bilhões, e isso só fica provável perto de 77 mil dados diferentes.

## Consequências
- Dois dados diferentes podem, raramente, ter o mesmo código. O código ajuda a investigar, não prova identidade.
- Telefone sem DDD tem código diferente do mesmo telefone com DDD.
- 11 números seguidos que são um telefone saem como `[NUMERO:...]` (ADR 0002), com código diferente de `(45) 99999-0000`.
- Uma chave curta é ignorada e **não** é trocada por `[CHAVE]` se aparecer no log.
- Python e C# usam o mesmo `casos/codigo.json`.

Para gerar uma chave:
```powershell
py -c "import secrets; print(secrets.token_hex(32))"
```
