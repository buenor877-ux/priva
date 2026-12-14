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
- [ ] `priva-log` ligado ao `logging`
- [ ] Texto de exceção também ocultado (RF09)
- [ ] Falha interna não grava o original (RF10)

**Pronto quando:** um programa de exemplo grava o log sem nenhum dado, com um erro de verdade no meio.

## Marco 5. Campos marcados e liberados
- [ ] Ocultar campo marcado (RF06)
- [ ] Liberar campo (RF07)

**Pronto quando:** `nome: Maria Teste` some e o número de pedido liberado continua.

## Marco 6. Código estável com chave
- [ ] `PRIVA_CHAVE` e código `[CPF:a3f9]` (RF08, RNF05)
- [ ] Recusar chave curta

**Pronto quando:** o mesmo CPF gera o mesmo código, e outra chave gera outro.

## Marco 7. Publicar a versão Python
- [ ] README com o problema, a instalação e **os limites**
- [ ] Medir a lentidão (RNF03)
- [ ] Conferir se o nome `priva` continua livre no PyPI e publicar

**Pronto quando:** em um computador limpo, instalar e proteger o primeiro log leva até 5 minutos (RNF02).

## Marco 8. C# e Serilog
- [ ] Núcleo em C# passando nos mesmos casos de teste
- [ ] `Priva.Serilog`
- [ ] ADR: completar a redação da Microsoft ou não

**Pronto quando:** Python e C# dão a mesma saída para todos os casos, com a mesma chave.

## Marco 9. `priva-guard`
- [ ] Procurar dado pessoal no código e nos arquivos de teste
- [ ] Rodar antes do commit e no GitHub Actions

**Pronto quando:** um commit com CPF em um arquivo de teste é barrado.
