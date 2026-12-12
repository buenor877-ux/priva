# ADR 0002. Números com cara de CPF são sempre ocultados

Data: 12/12/2026. Situação: aceita.

## Contexto
11 números seguidos podem ser um CPF, um celular com DDD ou um número de pedido. Um CPF digitado errado ainda é quase o CPF verdadeiro.

## Decisão
Ocultar sempre, válido ou não. O dígito verificador serve só para escolher o nome:
- a conta bate: `[CPF]`;
- a conta não bate: `[NUMERO]`.

CPF com pontos e traço sai sempre como `[CPF]` (RF01).

## Consequências
- Números que não são dados pessoais também somem. O programador pode liberar um campo (RF07).
- O log não afirma que um número é CPF quando pode não ser.
