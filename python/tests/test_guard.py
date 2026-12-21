import subprocess
import sys

import pytest

from priva import guard
from priva.guard import (
    conferir,
    esta_ignorado,
    instalar_hook,
    ler_conteudo,
    ler_ignorados,
    main,
    tipos_na_linha,
    varrer_texto,
)

CPF = "123.456.789-09"
CNPJ = "11.222.333/0001-81"


@pytest.mark.parametrize(
    ("linha", "esperado"),
    [
        (f'cpf = "{CPF}"', ["CPF"]),
        ('cpf = "12345678909"', ["CPF"]),  # sem pontos, dígito certo
        ('pedido = "12345678900"', []),  # 11 números com dígito errado não é CPF
        (f"cnpj = '{CNPJ}'", ["CNPJ"]),
        ('email = "maria.silva@gmail.com"', ["EMAIL"]),
        ('email = "teste@example.com"', []),  # domínio reservado para exemplo
        ('email = "a@servidor.test"', []),
        ('tel = "(45) 99999-0000"', ["TELEFONE"]),
        (f"{CPF} e maria@gmail.com", ["EMAIL", "CPF"]),
        (f'cpf = "{CPF}"  # priva-guard: ok', []),  # linha aceita
        ("def somar(a, b): return a + b", []),
    ],
)
def test_tipos_na_linha(linha, esperado):
    assert tipos_na_linha(linha) == esperado


def test_varrer_texto_diz_a_linha():
    texto = f"a = 1\nb = '{CPF}'\nc = 3\n"
    assert varrer_texto(texto) == [(2, ["CPF"])]


def test_ler_ignorados(tmp_path):
    assert ler_ignorados(tmp_path) == []
    (tmp_path / ".priva-guard").write_text("# comentário\n\ncasos/\n*.json\n", encoding="utf-8")
    assert ler_ignorados(tmp_path) == ["casos/", "*.json"]


def test_esta_ignorado():
    assert esta_ignorado("casos/cpf.json", ["casos/"])
    assert esta_ignorado("python/casos/cpf.json", ["casos/"])
    assert not esta_ignorado("meucasos/cpf.json", ["casos/"])
    assert esta_ignorado("a/b/dados.json", ["*.json"])
    assert esta_ignorado("tests/test_x.py", ["tests/*.py"])
    assert not esta_ignorado("src/x.py", ["tests/*.py"])


def preparar_repositorio(tmp_path):
    """Cria um repositório Git de mentira em uma pasta temporária."""
    for comando in (
        ["git", "init", "-q"],
        ["git", "config", "user.email", "teste@example.com"],
        ["git", "config", "user.name", "Teste"],
    ):
        subprocess.run(comando, cwd=tmp_path, check=True)
    return tmp_path


def adicionar(repo, nome, conteudo):
    arquivo = repo / nome
    arquivo.parent.mkdir(parents=True, exist_ok=True)
    arquivo.write_text(conteudo, encoding="utf-8")
    subprocess.run(["git", "add", nome], cwd=repo, check=True)


def test_conferir_barra_cpf_em_arquivo_de_teste(tmp_path):
    repo = preparar_repositorio(tmp_path)
    adicionar(repo, "tests/test_cliente.py", f'def test_x():\n    assert pegar("{CPF}")\n')
    adicionar(repo, "src/ok.py", "x = 1\n")

    assert conferir(repo, []) == ["tests/test_cliente.py:2: CPF"]


def test_conferir_respeita_o_arquivo_de_ignorados(tmp_path):
    repo = preparar_repositorio(tmp_path)
    adicionar(repo, "casos/cpf.json", f'["{CPF}"]\n')
    adicionar(repo, ".priva-guard", "casos/\n")

    assert conferir(repo, []) == []


def test_conferir_pula_binario_e_pastas_de_programa(tmp_path):
    repo = preparar_repositorio(tmp_path)
    (repo / "imagem.bin").write_bytes(b"\0\0" + CPF.encode())
    (repo / "node_modules").mkdir()
    (repo / "node_modules" / "x.js").write_text(CPF, encoding="utf-8")
    subprocess.run(["git", "add", "-f", "."], cwd=repo, check=True)

    assert conferir(repo, []) == []


def test_conferir_so_staged_le_a_versao_do_commit(tmp_path):
    repo = preparar_repositorio(tmp_path)
    adicionar(repo, "a.py", f'x = "{CPF}"\n')
    (repo / "a.py").write_text("x = 1\n", encoding="utf-8")  # corrigido, mas sem git add

    assert conferir(repo, [], so_staged=True) == ["a.py:1: CPF"]
    assert conferir(repo, []) == []  # a cópia do disco já está limpa


def test_conferir_com_caminhos(tmp_path):
    (tmp_path / "pasta").mkdir()
    (tmp_path / "pasta" / "a.txt").write_text(CPF, encoding="utf-8")
    (tmp_path / "b.txt").write_text("nada", encoding="utf-8")

    por_pasta = conferir(tmp_path, [str(tmp_path / "pasta")])
    assert len(por_pasta) == 1
    assert por_pasta[0].endswith("a.txt:1: CPF")
    assert conferir(tmp_path, [str(tmp_path / "b.txt")]) == []


def test_ler_conteudo_pula_o_que_nao_existe_e_o_que_e_grande(tmp_path, monkeypatch):
    assert ler_conteudo(tmp_path, "nao_existe.txt", so_staged=False) is None
    (tmp_path / "grande.txt").write_text("x" * 20, encoding="utf-8")
    monkeypatch.setattr(guard, "TAMANHO_MAXIMO", 10)
    assert ler_conteudo(tmp_path, "grande.txt", so_staged=False) is None
    # no staged, um arquivo que não está no Git também é pulado
    assert ler_conteudo(tmp_path, "grande.txt", so_staged=True) is None


def test_ler_conteudo_staged_grande(tmp_path, monkeypatch):
    repo = preparar_repositorio(tmp_path)
    adicionar(repo, "g.txt", "x" * 20)
    monkeypatch.setattr(guard, "TAMANHO_MAXIMO", 10)
    assert ler_conteudo(repo, "g.txt", so_staged=True) is None


def test_main_sai_com_1_e_nao_mostra_o_valor(tmp_path, monkeypatch, capsys):
    repo = preparar_repositorio(tmp_path)
    adicionar(repo, "tests/test_a.py", f'cpf = "{CPF}"\n')
    monkeypatch.chdir(repo)

    assert main([]) == 1
    saida = capsys.readouterr().out
    assert "tests/test_a.py:1: CPF" in saida
    assert CPF not in saida
    assert "123456789" not in saida


def test_main_sai_com_0_quando_limpo(tmp_path, monkeypatch, capsys):
    repo = preparar_repositorio(tmp_path)
    adicionar(repo, "a.py", "x = 1\n")
    monkeypatch.chdir(repo)

    assert main([]) == 0
    assert capsys.readouterr().out == ""


def test_main_fora_de_um_repositorio_git(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path.parent))

    assert main([]) == 2
    assert "repositório Git" in capsys.readouterr().err


def test_hook_barra_o_commit_com_cpf(tmp_path, monkeypatch):
    """O teste que importa (Marco 9): um commit com CPF em arquivo de teste é barrado."""
    repo = preparar_repositorio(tmp_path)
    monkeypatch.chdir(repo)
    assert main(["--instalar-hook"]) == 0

    adicionar(repo, "tests/test_a.py", f'cpf = "{CPF}"\n')
    # o hook roda o Python de quem instalou; garante que ele acha o pacote
    src = str(__import__("pathlib").Path(guard.__file__).parents[1])
    ambiente = {**__import__("os").environ, "PYTHONPATH": src}
    barrado = subprocess.run(
        ["git", "commit", "-q", "-m", "x"], cwd=repo, env=ambiente, capture_output=True, text=True
    )
    assert barrado.returncode != 0
    assert "priva-guard" in barrado.stdout + barrado.stderr

    adicionar(repo, "tests/test_a.py", "cpf = 'de mentira'\n")
    liberado = subprocess.run(
        ["git", "commit", "-q", "-m", "x"], cwd=repo, env=ambiente, capture_output=True, text=True
    )
    assert liberado.returncode == 0, liberado.stderr


def test_instalar_hook_nao_sobrescreve_hook_de_outra_pessoa(tmp_path, monkeypatch, capsys):
    repo = preparar_repositorio(tmp_path)
    monkeypatch.chdir(repo)
    hook = repo / ".git" / "hooks" / "pre-commit"
    hook.parent.mkdir(parents=True, exist_ok=True)
    hook.write_text("#!/bin/sh\necho outro\n", encoding="utf-8")

    assert main(["--instalar-hook"]) == 2
    assert "já existe" in capsys.readouterr().err
    assert hook.read_text(encoding="utf-8") == "#!/bin/sh\necho outro\n"

    # um hook do próprio priva-guard pode ser refeito
    hook.write_text("python -m priva.guard --staged\n", encoding="utf-8")
    assert instalar_hook(repo) == hook


def test_instalar_hook_fora_de_um_repositorio(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path.parent))

    assert main(["--instalar-hook"]) == 2
    assert "Não foi possível criar o hook" in capsys.readouterr().err


def test_executar_como_modulo(tmp_path):
    (tmp_path / "a.txt").write_text(CPF, encoding="utf-8")
    resultado = subprocess.run(
        [sys.executable, "-m", "priva.guard", str(tmp_path / "a.txt")],
        capture_output=True,
        text=True,
    )
    assert resultado.returncode == 1
