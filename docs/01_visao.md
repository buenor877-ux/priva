# 01. Visão do produto

## O problema
Para descobrir um erro, o programador manda o sistema registrar tudo o que vem do formulário, incluindo dados pessoais como nome, CPF, telefone e dados bancários.
Se o modo de depuração continua ligado no sistema em uso, esses dados, e até um diagnóstico médico, ficam gravados em texto nos arquivos de log, visíveis para quem não deveria ter acesso.

Consequências:
- a pessoa fica exposta a golpes e prejuízo financeiro;
- a empresa pode responder pela LGPD, pagar multas e indenizações;
- a empresa perde a imagem e a confiança dos clientes.

## Para quem
| Usuário | O que precisa |
|---|---|
| Principal: desenvolvedor back-end em Python ou C# | proteger os logs sem perder a capacidade de investigar erros |
| Secundário: líder técnico ou responsável pela LGPD | ter certeza de que a equipe toda está protegida |

## Objetivo da versão 1
Ocultar dados pessoais nos logs de sistemas Python e C#, mantendo a possibilidade de investigar erros.

## Prioridade
1. **Diferencial:** investigar erros sem ver o dado (o mesmo dado vira sempre o mesmo código).
2. **Construir primeiro:** ocultar de forma simples, funcionando sem configurar nada.

## O que já existe
Pesquisa feita em 12/12/2026, lendo as páginas dos projetos. Nenhum foi instalado ou testado.

| Ferramenta | Observação |
|---|---|
| tarja, pii-guard, lgpd-guard (Python) | entendem CPF e CNPJ; as páginas não informam integração com log |
| Microsoft.Extensions.Compliance.Redaction (.NET) | integra com log e gera código com chave; nada específico do Brasil |
| Serilog.Enrichers.Sensitive (.NET) | integra com log; CPF e CNPJ não vêm prontos |

Gerar um código com chave já existe. O espaço que não encontramos preenchido (a pesquisa não foi completa):

> **Pronto para log, em Python e C#, com o mesmo código para o mesmo dado nos dois.**

## O que o Priva NÃO é (versão 1)
- Não guarda senhas nem chaves de API.
- Não criptografa banco de dados.
- Não encontra sozinho informação em texto livre, como um diagnóstico (só em campo marcado).
- Não tem tela nem painel.
- **Não garante que a empresa cumpre a LGPD.** Ajuda a reduzir o risco.
- Não usa IA. Nome só é ocultado quando vem em um campo identificado.

## Como medimos o sucesso
| Indicador | Meta |
|---|---|
| CPFs ocultados | 100% dos formatos listados nos testes |
| Alarme falso | o menor possível; entre vazar e ocultar demais, ocultar |
| Instalação | primeiro log protegido em até 5 minutos |
| Lentidão | medida e publicada |
