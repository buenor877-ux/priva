# 02. Requisitos

Aprovados em 12/12/2026. Todos os exemplos usam dados fictícios.

## Requisitos funcionais

| Nº | O Priva... | Entrada | Saída |
|---|---|---|---|
| RF01 | oculta CPF com pontos e traço | `123.456.789-09` | `[CPF]` |
| RF02 | oculta 11 números seguidos ou com espaços: `[CPF]` se o dígito verificador bate, `[NUMERO]` se não bate | `11111111101` | `[NUMERO]` |
| RF03 | oculta CNPJ, inclusive com letras | `12.ABC.345/01DE-35` | `[CNPJ]` |
| RF04 | oculta e-mail | `maria@exemplo.com` | `[EMAIL]` |
| RF05 | oculta telefone | `(45) 99999-0000` | `[TELEFONE]` |
| RF06 | oculta campo marcado (nome, diagnóstico, dado bancário) | `nome: Maria Teste` | `nome: [OCULTO]` |
| RF07 | deixa o programador liberar um campo | `numero_pedido: 12345678901` | igual à entrada |
| RF08 | com chave secreta, gera o mesmo código para o mesmo dado | CPF | `[CPF:48a522a8]` (ADR 0006) |
| RF09 | oculta também nas mensagens de erro (exceções) | erro com CPF | erro com `[CPF]` |
| RF10 | se falhar por dentro, nunca grava o texto original | qualquer | `[FALHA AO OCULTAR]` |

## Regra do CPF
Todo número com cara de CPF é ocultado, **válido ou não**. Um CPF digitado errado ainda é quase o CPF verdadeiro.
O custo é ocultar números que não são CPF. O RF07 reduz esse custo.

## Requisitos não funcionais

| Nº | Regra |
|---|---|
| RNF01 | 100% dos CPFs nos formatos listados nos testes |
| RNF02 | instalar e proteger o primeiro log em até 5 minutos |
| RNF03 | a lentidão é medida e publicada |
| RNF04 | não envia nada para a internet |
| RNF05 | a chave secreta e o dado original nunca aparecem no log |
| RNF06 | só dados fictícios no projeto |

## Ordem e linguagens
- Versão 1: Python primeiro, C# depois.
- As duas passam pelo **mesmo arquivo de casos de teste** (entrada e saída esperada).
- Rust fica como possibilidade para a versão 2.
