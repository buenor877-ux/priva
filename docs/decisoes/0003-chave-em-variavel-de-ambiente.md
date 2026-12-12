# ADR 0003. A chave secreta vem de uma variável de ambiente

Data: 12/12/2026. Situação: aceita.

## Contexto
O código estável (`[CPF:a3f9]`) é gerado com uma chave. Quem tem a chave consegue testar todos os CPFs e descobrir qual gerou cada código.

## Decisão
A chave é lida da variável de ambiente `PRIVA_CHAVE`. Nunca fica no código nem no log.

## Consequências
- Sem a variável, o Priva funciona do mesmo jeito e sai `[CPF]`, sem código.
- Chave curta demais é recusada: o Priva avisa e age como se não houvesse chave.
- Python e C# precisam da mesma chave para gerar o mesmo código.
- Trocar a chave muda os códigos: logs antigos e novos deixam de se ligar.
