# Relatório do Marco 7: Publicar a versão Python

Feito em 20/12/2026 (branch `marco-7/publicar`). **Publicado no PyPI em 25/12/2026** (versão 0.1.0): https://pypi.org/project/priva/

## O que foi feito
| Item | Onde |
|---|---|
| Regra de contexto para `cnpj` e `telefone` | `cnpj.py`, `telefone.py`, `casos/contexto.json` |
| Lista de campos maior, mostrada no README | `campos.py`, `python/README.md` |
| README do pacote: problema, instalação, limites | `python/README.md` |
| Dados do pacote e licença | `python/pyproject.toml`, `python/LICENSE` |
| Medição de lentidão e de alterações indevidas (RNF03) | `python/medicao/` |

## Medições
Windows 11, Python 3.14.7.

| Mensagem | Tempo por mensagem |
|---|---|
| sem dado | cerca de 28 µs |
| com CPF e e-mail | cerca de 38 µs |
| 2 mil caracteres | cerca de 700 µs |

Linhas sem dado pessoal alteradas na amostra: **4 de 40 (10%)**: 2 por nome de campo e 2 por serem 11 números seguidos. Eram 7 antes de tirar `name` e `address` da lista padrão. A amostra foi escrita para este projeto, com casos difíceis de propósito. Ela **não** diz qual será a taxa em um sistema real.

## Instalação (RNF02)
Pacote montado e instalado em um ambiente virtual novo, com o primeiro log protegido, em cerca de 8 segundos. Não foi testado em um computador limpo de verdade, sem Python.

## Publicar no PyPI (Leonardo faz)
O nome `priva` estava livre em 20/12/2026 (o PyPI ainda pode recusar um nome parecido com outro). **Publicar não tem volta:** uma versão enviada não pode ser enviada de novo.

Publica-se pelo GitHub Actions, **sem token** (Trusted Publishing): o PyPI aceita o pedido porque ele vem deste repositório. Publicar por token no terminal falhou várias vezes em 25/12/2026 (colagem e 403) e foi abandonado.

Uma vez só:
1. Criar a conta em pypi.org, com verificação em duas etapas.
2. Em https://pypi.org/manage/account/publishing/, em "Add a new pending publisher", preencher: PyPI Project Name `priva`, Owner `buenor877-ux`, Repository name `priva`, Workflow name `publicar.yml`, Environment name `pypi`.

Para publicar:

3. No GitHub, aba **Actions → Publicar no PyPI → Run workflow**, na `main`.

Em uma versão nova, mudar antes o número da versão em `python/pyproject.toml`.

**Conferido depois de publicar:** em um ambiente virtual novo, `pip install priva` e `proteger()` gravaram `CPF [CPF]`. Não foi testado em outro computador.

## Quem fez o quê
- Claude escreveu o código, os testes e os documentos.
- Leonardo revisa, faz o commit, o pull request, o merge e a publicação.

## Próximo
Marco 8: C# e Serilog.
