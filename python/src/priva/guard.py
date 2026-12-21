"""priva-guard: procura dado pessoal no código e nos arquivos de teste (Marco 9).

Serve para barrar o commit (ou o GitHub Actions) quando um CPF, CNPJ, e-mail ou telefone
de verdade foi escrito em um arquivo. Usa as mesmas regras do Priva, então um número que
não é CPF (dígito errado) não é barrado.

O valor achado nunca é mostrado: a saída diz só o arquivo, a linha e o tipo.
"""

import argparse
import fnmatch
import re
import subprocess
import sys
from pathlib import Path

from priva.cnpj import ocultar_cnpj
from priva.cpf import ocultar_cpf
from priva.emails import PROCURA_EMAIL, ocultar_email
from priva.telefone import ocultar_telefone

# Uma linha com este texto (em comentário) é aceita: o dado ali é de mentira.
MARCA_DE_OK = "priva-guard: ok"
ARQUIVO_DE_IGNORADOS = ".priva-guard"
TAMANHO_MAXIMO = 1_000_000  # arquivos maiores que 1 MB são pulados

# Pastas que nunca são lidas.
PASTAS_PULADAS = {".git", ".venv", "node_modules", "bin", "obj", "__pycache__", "dist", "build"}

# Domínios reservados para exemplo (RFC 2606): um e-mail deles nunca é de uma pessoa.
DOMINIOS_DE_EXEMPLO = re.compile(
    r"@(?:[A-Za-z0-9-]+\.)*(?:example\.(?:com|org|net)|[A-Za-z0-9-]+\.(?:test|invalid|example))$",
    re.IGNORECASE,
)

# (nome do tipo, função que oculta, marcador que ela deixa no texto)
TIPOS = (
    ("EMAIL", ocultar_email),
    ("CNPJ", ocultar_cnpj),
    ("CPF", ocultar_cpf),
    ("TELEFONE", ocultar_telefone),
)


def tipos_na_linha(linha: str) -> list[str]:
    """Diz quais tipos de dado pessoal existem na linha. Ex.: ["CPF", "EMAIL"]."""
    if MARCA_DE_OK in linha:
        return []

    # e-mails de exemplo (example.com) são tirados antes, para não serem barrados
    linha = PROCURA_EMAIL.sub(
        lambda achado: "" if DOMINIOS_DE_EXEMPLO.search(achado[0]) else achado[0], linha
    )

    achados = []
    for nome, ocultar_um_tipo in TIPOS:
        # chave=None: o marcador é sempre [TIPO]. [NUMERO] (dígito errado) não conta.
        if f"[{nome}]" in ocultar_um_tipo(linha, None):
            achados.append(nome)
    return achados


def varrer_texto(texto: str) -> list[tuple[int, list[str]]]:
    """Devolve (número da linha, tipos achados) para cada linha com dado pessoal."""
    achados = []
    for numero, linha in enumerate(texto.splitlines(), start=1):
        tipos = tipos_na_linha(linha)
        if tipos:
            achados.append((numero, tipos))
    return achados


def ler_ignorados(raiz: Path) -> list[str]:
    """Lê o arquivo .priva-guard: um padrão por linha, `#` começa um comentário."""
    arquivo = raiz / ARQUIVO_DE_IGNORADOS
    if not arquivo.is_file():
        return []
    linhas = arquivo.read_text(encoding="utf-8").splitlines()
    return [linha.strip() for linha in linhas if linha.strip() and not linha.startswith("#")]


def esta_ignorado(caminho: str, padroes: list[str]) -> bool:
    """`pasta/` ignora a pasta inteira; `*.json` e `pasta/*.txt` seguem o fnmatch."""
    for padrao in padroes:
        if padrao.endswith("/"):
            if caminho.startswith(padrao) or f"/{padrao}" in f"/{caminho}":
                return True
        elif fnmatch.fnmatch(caminho, padrao) or fnmatch.fnmatch(
            caminho.rsplit("/", 1)[-1], padrao
        ):
            return True
    return False


def _git(raiz: Path, *argumentos: str) -> bytes:
    resultado = subprocess.run(["git", *argumentos], cwd=raiz, capture_output=True, check=True)
    return resultado.stdout


def listar_arquivos(raiz: Path, caminhos: list[str], so_staged: bool) -> list[str]:
    """Lista os arquivos a conferir, com caminhos relativos à raiz e com `/`."""
    if so_staged:
        saida = _git(raiz, "diff", "--cached", "--name-only", "--diff-filter=ACM", "-z")
        return [nome for nome in saida.decode("utf-8").split("\0") if nome]
    if not caminhos:
        saida = _git(raiz, "ls-files", "-z")
        return [nome for nome in saida.decode("utf-8").split("\0") if nome]

    arquivos = []
    for caminho in caminhos:
        pasta_ou_arquivo = Path(caminho)
        if pasta_ou_arquivo.is_dir():
            for achado in sorted(pasta_ou_arquivo.rglob("*")):
                if achado.is_file() and not PASTAS_PULADAS & set(achado.parts):
                    arquivos.append(achado.as_posix())
        else:
            arquivos.append(pasta_ou_arquivo.as_posix())
    return arquivos


def ler_conteudo(raiz: Path, caminho: str, so_staged: bool) -> str | None:
    """Lê o arquivo (no staged, a versão que vai para o commit). None se não for texto."""
    try:
        if so_staged:
            dados = _git(raiz, "show", f":{caminho}")
        else:
            arquivo = raiz / caminho
            if not arquivo.is_file() or arquivo.stat().st_size > TAMANHO_MAXIMO:
                return None
            dados = arquivo.read_bytes()
    except (OSError, subprocess.CalledProcessError):
        return None

    if len(dados) > TAMANHO_MAXIMO or b"\0" in dados[:8000]:  # arquivo binário
        return None
    return dados.decode("utf-8", errors="replace")


def conferir(raiz: Path, caminhos: list[str], so_staged: bool = False) -> list[str]:
    """Devolve uma mensagem `arquivo:linha: TIPO` para cada dado pessoal achado."""
    ignorados = ler_ignorados(raiz)
    mensagens = []
    for caminho in listar_arquivos(raiz, caminhos, so_staged):
        if esta_ignorado(caminho, ignorados) or PASTAS_PULADAS & set(caminho.split("/")):
            continue
        texto = ler_conteudo(raiz, caminho, so_staged)
        if texto is None:
            continue
        for numero, tipos in varrer_texto(texto):
            mensagens.append(f"{caminho}:{numero}: {', '.join(tipos)}")
    return mensagens


def instalar_hook(raiz: Path) -> Path:
    """Cria o hook de pre-commit que roda `priva-guard --staged`."""
    caminho = Path(raiz, _git(raiz, "rev-parse", "--git-path", "hooks/pre-commit").decode().strip())
    if caminho.exists() and "priva.guard" not in caminho.read_text(encoding="utf-8"):
        raise FileExistsError(f"já existe um pre-commit que não é do priva-guard: {caminho}")

    python = Path(sys.executable).as_posix()
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(f'#!/bin/sh\n"{python}" -m priva.guard --staged\n', encoding="utf-8")
    caminho.chmod(0o755)
    return caminho


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="priva-guard",
        description="Procura CPF, CNPJ, e-mail e telefone escritos em arquivos.",
    )
    parser.add_argument("caminhos", nargs="*", help="arquivos ou pastas (padrão: todos do Git)")
    parser.add_argument("--staged", action="store_true", help="só o que vai para o commit")
    parser.add_argument("--instalar-hook", action="store_true", help="cria o pre-commit do Git")
    argumentos = parser.parse_args(argv)
    raiz = Path.cwd()

    if argumentos.instalar_hook:
        try:
            print(f"Hook criado em {instalar_hook(raiz)}")
        except (FileExistsError, subprocess.CalledProcessError) as erro:
            print(f"Não foi possível criar o hook: {erro}", file=sys.stderr)
            return 2
        return 0

    try:
        mensagens = conferir(raiz, argumentos.caminhos, argumentos.staged)
    except (OSError, subprocess.CalledProcessError) as erro:
        print(
            f"Não foi possível listar os arquivos (é um repositório Git?): {erro}", file=sys.stderr
        )
        return 2

    if not mensagens:
        return 0
    print("priva-guard: dado pessoal encontrado (o valor não é mostrado):")
    for mensagem in mensagens:
        print(f"  {mensagem}")
    print(
        f"Se for de mentira, troque por outro valor, escreva '{MARCA_DE_OK}' em um comentário "
        f"na linha, ou liste o arquivo em {ARQUIVO_DE_IGNORADOS}."
    )
    return 1


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
