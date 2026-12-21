# ADR 0010. priva-guard: procurar dado pessoal nos arquivos

Data: 21/12/2026. Situação: aceita.

## Contexto
O Priva esconde dado pessoal no log. Mas o dado também vaza quando alguém cola um CPF de verdade em um arquivo de teste e faz o commit. O marco 9 pede uma conferência antes do commit e no GitHub Actions.

## Decisão
- `priva-guard` é um módulo do pacote Python (`priva/guard.py`), com o comando `priva-guard`. Ele **reaproveita as regras do núcleo** (CPF e CNPJ com dígito verificador, e-mail, telefone). Um número de 11 dígitos com dígito errado (o `[NUMERO]` do ADR 0002) **não** é barrado.
- Não usa campos marcados (`nome:`): em código, `nome = ...` é só uma variável.
- **O valor achado nunca é mostrado.** A saída é `arquivo:linha: TIPO`. Mostrar o CPF no terminal ou no log do CI seria vazar o mesmo dado que ele quer barrar.
- Três modos: sem argumento (todos os arquivos do Git, para o CI), `--staged` (a versão que vai para o commit, lida do índice do Git) e `--instalar-hook` (cria o `pre-commit`).
- Como aceitar dado de mentira:
  1. comentário `priva-guard: ok` na própria linha;
  2. arquivo `.priva-guard` na raiz, com uma pasta (`casos/`) ou um padrão (`*.json`) por linha;
  3. e-mails de domínios reservados para exemplo (`example.com`, `.org`, `.net`, `.test`, `.invalid`) nunca são barrados.
- Arquivos binários, maiores que 1 MB, e as pastas `.git`, `.venv`, `node_modules`, `bin`, `obj` são pulados.
- `--instalar-hook` não sobrescreve um `pre-commit` que já existe e não é do priva-guard.
- Códigos de saída: 0 limpo, 1 achou dado pessoal, 2 erro (não é um repositório Git, hook já existe).
- O CI roda `python -m priva.guard` em todo o repositório.

## Alternativas descartadas
- **pre-commit framework (`.pre-commit-hooks.yaml`):** exige que a pessoa já use a ferramenta e não dá para testar aqui. O hook simples do Git funciona sem nada a mais. Pode entrar depois.
- **Mostrar o trecho achado:** ajuda a achar a linha, mas vaza o dado. A linha e o tipo bastam.
- **Ler o histórico do Git:** é outro problema (limpar commits antigos), fica fora do v1.

## Consequências
- O guard acha só o que o núcleo acha: dado em uma linha, em arquivo de texto. Dado partido em duas linhas, por extenso ou dentro de zip/binário passa.
- **O hook roda o Python de quem o instalou** (o caminho fica gravado no hook). Se o ambiente virtual for apagado, o hook falha e barra o commit até ser instalado de novo. É o lado seguro.
- O hook pode ser pulado com `git commit --no-verify`. Por isso o CI também roda: ele é a barreira que não se pula.
- No próprio Priva, quase todas as pastas têm dado de mentira de propósito e estão em `.priva-guard`. O guard confere pouco aqui; o valor dele está nos projetos que usam o Priva.
