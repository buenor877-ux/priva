# Relatório do Marco 5: Campos marcados e liberados

Concluído em 18/12/2026 (branch `marco-5/campos`).

## O que foi feito
| Item | Onde |
|---|---|
| Ocultar campo marcado: `nome: Maria Teste` vira `nome: [OCULTO]` (RF06) | `python/src/priva/campos.py` |
| Liberar campo: `numero_pedido: 12345678901` continua igual (RF07) | idem |
| Campos padrão e opções `ocultar_campos` e `liberar_campos` | `python/src/priva/nucleo.py`, `python/src/priva/log.py` |
| Casos de teste compartilhados com o C# | `casos/campos.json` |
| Exemplo atualizado: nomes somem, pedido continua | `python/exemplos/cadastro.py` |
| Decisão registrada | `docs/decisoes/0005-campos-marcados-e-liberados.md` |

## Resultado
- 147 testes passando, 100% de cobertura, Ruff sem avisos.
- O log do exemplo agora sai assim:
  ```text
  INFO Cadastrando documento [CPF], e-mail [EMAIL]
  INFO numero_pedido: 12345678901
  ERROR Erro ao cadastrar {'nome': '[OCULTO]', 'cpf': '[CPF]'}
  KeyError: 'email'
  ```
- Nada do que já funcionava mudou: os testes dos marcos 1 a 4 passam sem alteração.
- Corrigido no mesmo marco: chamar `proteger()` duas vezes no mesmo logger ignorava a segunda chamada sem avisar. Agora os campos são somados (ADR 0005).

## Para estudar
- **Marcar:** `campos.py` monta uma busca por "nome do campo + `:` ou `=` + valor". O valor pode vir entre aspas ou solto, e só o valor é trocado.
- **Liberar:** o valor liberado é guardado, no texto fica um marcador, a procura de CPF/CNPJ/e-mail/telefone roda, e o valor volta. É assim que o número do pedido escapa da regra dos 11 números (ADR 0002).
- **Liberar vence marcar.** Veja o caso `liberar vence sobre o campo padrão` em `casos/campos.json`.
- **Limites:** nome em texto livre não é achado, e valor solto com vírgula (`nome: Silva, Maria`) deixa o resto à mostra.

## Problemas conhecidos
Os limites que sobraram deste marco e do ADR 0004 estão em `docs/04_marcos.md`, na seção "Problemas conhecidos", cada um com o marco onde entra.

## Quem fez o quê
- Claude escreveu o código, os testes e os documentos.
- Leonardo revisa, faz o commit, o pull request e o merge.

## Próximo
Marco 6: código estável com chave (`PRIVA_CHAVE`, `[CPF:a3f9]`) e recusar chave curta (RF08, RNF05).
