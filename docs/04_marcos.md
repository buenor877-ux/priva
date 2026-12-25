# 04. Marcos

Cada marco é uma branch com pull request, com testes passando, e termina com um relatório curto em `docs/relatorios/`.
As semanas são estimativas.

| # | Marco | Semanas |
|---|---|---|
| 1 | Fundação | 1 |
| 2 | Núcleo com CPF | 1 a 2 |
| 3 | Os outros dados | 1 a 2 |
| 4 | Encaixe no log do Python | 1 a 2 |
| 5 | Campos marcados e liberados | 1 |
| 6 | Código estável com chave | 1 |
| 7 | Publicar a versão Python | 1 |
| 8 | C# e Serilog | 2 a 3 |
| 9 | `priva-guard` | 1 a 2 |

## Marco 1. Fundação
- [x] Repositório Git com `.gitignore`
- [x] Projeto Python com `pyproject.toml`, Ruff e pytest
- [x] Um teste de exemplo
- [x] GitHub Actions rodando os testes
- [x] SonarCloud ligado ao repositório público, com selo no README

**Pronto quando:** o teste passa no seu computador e no GitHub, e o SonarCloud mostra o resultado.

## Marco 2. Núcleo com CPF
- [x] Arquivo de casos de teste (entrada e saída esperada)
- [x] Função que confere o dígito verificador do CPF (escrita por Claude e Copilot; **o Leonardo estudou, comentou e explicou**)
- [x] RF01 e RF02

**Pronto quando:** 100% dos casos de CPF passam e você explica a função sem ler.

## Marco 3. Os outros dados
- [x] CNPJ, inclusive com letras (RF03)
- [x] E-mail (RF04)
- [x] Telefone (RF05)
- [x] Testes de alarme falso: textos comuns que não podem ser ocultados

**Pronto quando:** RF03 a RF05 passam, e a ordem de procura está registrada em um ADR.

## Marco 4. Encaixe no log do Python
- [x] `priva-log` ligado ao `logging`
- [x] Texto de exceção também ocultado (RF09)
- [x] Falha interna não grava o original (RF10)

**Pronto quando:** um programa de exemplo grava o log sem nenhum dado, com um erro de verdade no meio.

## Marco 5. Campos marcados e liberados
- [x] Ocultar campo marcado (RF06)
- [x] Liberar campo (RF07)

**Pronto quando:** `nome: Maria Teste` some e o número de pedido liberado continua.

## Marco 6. Código estável com chave
- [x] `PRIVA_CHAVE` e código `[CPF:48a522a8]` (RF08, RNF05)
- [x] Recusar chave curta

**Pronto quando:** o mesmo CPF gera o mesmo código, e outra chave gera outro.

## Marco 7. Publicar a versão Python
- [x] README com o problema, a instalação e **os limites**
- [x] Medir a lentidão (RNF03)
- [x] Conferir se o nome `priva` continua livre no PyPI e publicar (0.1.0, em 25/12/2026)

- [x] Aumentar a lista de campos padrão (nomes em inglês e mais dados pessoais) e **mostrar a lista no README**
- [x] Regra de contexto: ocultar o valor logo depois de `cnpj` e `telefone`, mesmo com dígito errado (ADR 0004)
- [x] Medir quantos valores não pessoais são ocultados pelos campos padrão (`nome`, `conta`)

**Pronto quando:** em um computador limpo, instalar e proteger o primeiro log leva até 5 minutos (RNF02).

## Marco 8. C# e Serilog
- [x] Núcleo em C# passando nos mesmos casos de teste
- [x] `Priva.Serilog`
- [x] ADR: completar a redação da Microsoft ou não (ADR 0008: não)
- [x] Conferir se as regras de aspas, vírgula e campo liberado (`casos/campos.json`) saem iguais em C# (ADR 0009)

**Pronto quando:** Python e C# dão a mesma saída para todos os casos, com a mesma chave.

## Marco 9. `priva-guard`
- [x] Procurar dado pessoal no código e nos arquivos de teste (`priva.guard`, ADR 0010)
- [x] Rodar antes do commit (`--instalar-hook`) e no GitHub Actions

**Pronto quando:** um commit com CPF em um arquivo de teste é barrado.

## Problemas conhecidos
Cada problema achado em um marco entra aqui e no marco onde será resolvido. Assim os documentos e o código não divergem.

| Achado em | Problema | Onde entra |
|---|---|---|
| Marco 3 (ADR 0004) | CNPJ com letras, errado e sem pontuação, aparece no log | **Resolvido no Marco 7** (só com a palavra antes) |
| Marco 3 (ADR 0004) | Telefone fixo sem DDD (`3333-0000`) não é ocultado | **Resolvido no Marco 7** (só com a palavra antes) |
| Marco 3 (ADR 0004) | Lista de alarmes falsos cresce | Sempre: cada caso novo entra em `casos/geral.json` |
| Marco 5 (ADR 0005) | `nome` e `conta` ocultam valores que não são pessoais | **Medido no Marco 7**: 4 de 40 linhas na amostra; a saída é liberar o campo |
| Marco 5 (ADR 0005) | Lista de campos só em português; quem não a conhece pode achar que tudo está coberto | **Resolvido no Marco 7** |
| Marco 5 (ADR 0005) | Nome em texto livre não é achado; `nome: Silva, Maria` deixa `Maria` à mostra | **Registrado como limite no README** |
| Marco 5 | `proteger()` chamado duas vezes ignorava a segunda chamada | **Resolvido no Marco 5** |
| Marco 5 | Regras de aspas, vírgula e campo liberado ainda não existem em C# | **Resolvido no Marco 8** (ADR 0009) |
| Marco 6 (ADR 0006) | Telefone sem DDD ou só com números ganha código diferente do formatado | **Registrado como limite no README** |
| Marco 6 (ADR 0006) | Sem `PRIVA_CHAVE` ou com chave curta o log sai sem código | **Explicado no README (Marco 7)** |
| Marco 7 | Campo com outra estrutura (`endereco: {...}`) só é ocultado até a primeira vírgula | Limite no README; rever antes da versão 1.0 |
| Marco 7 (ADR 0007) | `name` e `address` ocultavam muito em logs que não falam de pessoas | **Resolvido:** saíram da lista padrão |
| Marco 8 (ADR 0009) | Dígitos fora do plano básico do Unicode (`𝟎`) contam como número no Python e não no C# | Diferença conhecida; não afeta números brasileiros |
| Marco 9 (ADR 0010) | O guard só confere arquivos de texto, linha por linha: dado dividido em duas linhas, escrito por extenso ou dentro de arquivo binário/zip não é achado | Limite no README |
| Marco 9 (ADR 0010) | O guard não olha o histórico do Git: um CPF já commitado antes continua lá | Limite no README; para o passado, usar outra ferramenta |
| Marco 9 (ADR 0010) | O próprio Priva precisa listar suas pastas de exemplo em `.priva-guard`, então o guard confere pouco do repositório | Aceito: o dado aqui é de mentira |
| Marco 9 (ADR 0010) | O guard em C# não existe; ele confere qualquer arquivo, mas só se instala pelo pacote Python | Rever junto com o NuGet |
| Publicação | Publicar no PyPI com token pelo terminal falhou várias vezes | **Resolvido:** workflow `publicar.yml`, sem token |
| Marco 8 (ADR 0008) | Só protege saídas do Serilog que aceitam um formatador | Rever antes de publicar o pacote NuGet |
| Marco 8 | Expressões regulares do C# sem tempo limite (achado pelo SonarCloud) | **Resolvido:** limite de 2 segundos (ADR 0009) |
| Marco 8 | O SonarCloud não analisava o C# | **Resolvido depois do Marco 9:** `sonarcloud.yml` usa o SonarScanner for .NET; o `sonar-project.properties` saiu |
