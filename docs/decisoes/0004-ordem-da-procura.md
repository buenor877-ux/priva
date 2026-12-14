# ADR 0004. Ordem da procura e regras do CNPJ e do telefone

Data: 14/12/2026. Situação: aceita.

## Contexto
Um tipo de dado pode conter outro: `12345678909@exemplo.com` tem um CPF dentro de um e-mail, e um CNPJ tem 14 números, que incluem 11 seguidos.
O CNPJ agora pode ter letras (`12.ABC.345/01DE-35`), e 14 letras e números sem pontuação também podem ser um código qualquer, como um token.

## Decisão
**Ordem:** e-mail, CNPJ, CPF, telefone. O maior e mais específico vem primeiro.

**CNPJ:**
- com pontos, barra e traço: sempre `[CNPJ]`, válido ou não, como o CPF;
- 14 números seguidos: `[CNPJ]` se o dígito bate, `[NUMERO]` se não bate (mesma regra do ADR 0002);
- 14 letras e números sem pontuação: `[CNPJ]` só se o dígito bate; se não bate, fica como está.
- só letras maiúsculas; números todos iguais não são CNPJ.

**Telefone:**
- com DDD (entre parênteses ou seguido de espaço), com ou sem `+55`, celular ou fixo;
- sem DDD, só o celular com traço (`99999-0000`);
- só números (`45999990000`) seguem a regra dos 11 números do ADR 0002.

## Consequências
- Um CNPJ com letras digitado errado e sem pontuação aparece no log. Ocultar todo código de 14 letras e números esconderia tokens e identificadores que ajudam a investigar erros.
- Telefone fixo sem DDD (`3333-0000`) não é ocultado: parece demais com outros números.
- A lista de textos comuns que não podem ser ocultados fica em `casos/geral.json` e cresce quando aparecer um alarme falso.
