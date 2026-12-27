#!/usr/bin/env python3
"""Garante que cada agente do fy mode só altera os arquivos do próprio papel.

  papeis.py bloqueio                          hook PreToolUse: recusa a edição fora do papel
  papeis.py foto <projeto> <pasta-da-foto>    antes de lançar o agente
  papeis.py conferir <papel> <pasta-da-foto>  depois: lista o que mudou; sai com 1 se houve violação

O bloqueio cobre as ferramentas de edição. A foto cobre também o que foi alterado
por comando no terminal. Ficam fora da conferência: arquivos ignorados pelo git,
submódulos, outros repositórios dentro do projeto e resíduos de rodar os testes.
Este script nunca grava no projeto: na violação, diz onde está o conteúdo de antes.

O papel de cada arquivo sai do nome e da pasta. Quando o nome engana, o projeto
corrige num .fy-mode.json na raiz, com padrões de caminho (* vale para qualquer trecho):
  {"codigo": ["app/temporal/test_*.py"], "testes": ["apoio/*"], "documentos": ["docs/checkout.md"]}
"""
import fnmatch
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

SO_LEITURA = {"revisor", "auditor", "especialista-de-testes", "analista-de-premissa", "avaliador-de-tela"}
PAPEIS = SO_LEITURA | {"mapeador", "autor-de-testes", "implementador"}

PASTAS_DE_TESTE = {
    "tests", "test", "__tests__", "__mocks__", "__snapshots__", "__fixtures__", "fixtures",
    "testdata", "testing", "mocks", "e2e", "cypress", "androidtest", "commontest",
}
NOMES_DE_TESTE = (
    "*.spec.*", "*.test.*", "*.cy.*", "test_*.py", "tests.py", "conftest.py", "*.feature",
    "*_test.go", "*_test.py", "*_test.dart", "*_test.exs", "*_test.rb", "*_test.js", "*_test.ts",
    "*_spec.rb", "*_spec.js", "*_spec.ts",
    # dados e apoio
    "*.mock.*", "*.mocks.*", "*.stub.*", "*.fixture.*", "*.fixtures.*", "*.testing.*", "factories.py",
    # configuração que liga e desliga testes
    "phpunit*.xml", "phpunit.xml.dist", "pytest.ini", ".pytest.ini", "pytest.toml", "tox.ini",
    ".env.test", ".env.testing", ".env.dusk.*", "tsconfig.spec.json", "setup-jest.*", "test-setup.*",
    "jest.config.*", "jest.setup.*", "vitest.*", "vitest-*.config.*", "karma.conf.*",
    "cypress.config.*", "playwright.config.*",
)
# App.Tests/, MyAppTests/
PASTA_DE_TESTE_COMPOSTA = re.compile(r"[a-z0-9.]Tests$")
CONFIGURACAO = ".fy-mode.json"

DOCUMENTOS = {
    "spec.md", "plan.md", "plano.md", "esperado.md", "causa.md", "pedido.md", "conformidade.md",
    "catalogo-testes.md", "testes-manuais.md", "opinioes.md", "achados.md", "trocas.md",
}
PASTAS_DE_PLANEJAMENTO = {"specs", "plans", "planos", "mockup", "mockups"}
PASTAS_DE_DOCUMENTO = {"docs", "doc", "documentacao", "specs", "mockup", "mockups"}
EXTENSOES_DE_DOCUMENTO = {".md", ".txt", ".html", ".png", ".jpg", ".jpeg", ".webp", ".svg", ".pdf"}

PASTAS_DE_RESIDUO = {
    "__pycache__", ".pytest_cache", ".phpunit.cache", ".mypy_cache", ".ruff_cache", ".nyc_output", ".angular",
}
PASTAS_DE_RESIDUO_NA_RAIZ = {"coverage", "htmlcov", "test-results", "playwright-report"}
NOMES_DE_RESIDUO = {".phpunit.result.cache", ".coverage", ".DS_Store"}
NOMES_DE_RESIDUO_NA_RAIZ = {"coverage.xml", "junit.xml"}


def raiz_git(caminho):
    atual = os.path.dirname(caminho)
    while True:
        if os.path.exists(os.path.join(atual, ".git")):
            return atual
        acima = os.path.dirname(atual)
        if acima == atual:
            return None
        atual = acima


def separar(rel):
    *pastas, nome = rel.split("/")
    return pastas, nome


def eh_mapa(rel):
    pastas, nome = separar(rel.lower())
    return nome == "mapa.md" or ("mapas" in pastas and nome.endswith(".md"))


def eh_documento(rel):
    pastas, nome = separar(rel.lower())
    if nome in DOCUMENTOS:
        return True
    extensao = os.path.splitext(nome)[1]
    if PASTAS_DE_DOCUMENTO & set(pastas):
        return extensao in EXTENSOES_DE_DOCUMENTO and (
            bool((PASTAS_DE_PLANEJAMENTO | {"bugs", "saidas"}) & set(pastas)) or nome.startswith("mockup.")
        )
    # fora da pasta de documentação, "planos" pode ser uma tela do produto
    return extensao == ".md" and bool(PASTAS_DE_PLANEJAMENTO & set(pastas))


def eh_teste(rel):
    pastas, nome = separar(rel)
    if "environments" in pastas and nome.startswith("environment."):
        return False  # configuração de ambiente do Angular
    minusculas = {p.lower() for p in pastas}
    return (
        bool(PASTAS_DE_TESTE & minusculas)
        or {"database", "factories"} <= minusculas
        or (bool(pastas) and pastas[0].lower() == "spec")
        or (nome == "test.ts" and pastas[-1:] == ["src"])
        or any(PASTA_DE_TESTE_COMPOSTA.search(p) for p in pastas)
        or any(fnmatch.fnmatch(nome.lower(), n) for n in NOMES_DE_TESTE)
    )


def eh_residuo(rel):
    pastas, nome = separar(rel)
    return (
        bool(PASTAS_DE_RESIDUO & set(pastas))
        or bool(pastas and pastas[0] in PASTAS_DE_RESIDUO_NA_RAIZ)
        or nome in NOMES_DE_RESIDUO
        or (not pastas and nome in NOMES_DE_RESIDUO_NA_RAIZ)
        or nome.startswith(".coverage.")
    )


def tipo(rel, raiz=None):
    """teste, documento, mapa ou codigo. O .fy-mode.json do projeto vale mais que o nome."""
    caminho = os.path.join(raiz, CONFIGURACAO) if raiz else ""
    if os.path.isfile(caminho):
        try:
            with open(caminho, encoding="utf-8") as f:
                regras = json.load(f)
            for chave, nome in (("documentos", "documento"), ("testes", "teste"), ("codigo", "codigo")):
                if any(fnmatch.fnmatchcase(rel, p) for p in regras.get(chave, [])):
                    return nome
        except (ValueError, AttributeError, TypeError):
            print(f"{CONFIGURACAO} inválido: ignorado", file=sys.stderr)
    if eh_mapa(rel):
        return "mapa"
    if eh_documento(rel):
        return "documento"
    return "teste" if eh_teste(rel) else "codigo"


def motivo_da_recusa(papel, rel, raiz=None):
    """None quando o papel pode alterar o arquivo; senão, o motivo."""
    if papel in SO_LEITURA:
        return f"o papel {papel} não altera nenhum arquivo"
    if rel == CONFIGURACAO:
        return "só o coordenador altera a configuração do fy mode"
    qual = tipo(rel, raiz)
    if papel == "mapeador":
        return None if qual == "mapa" else "o mapeador só escreve o mapa (mapa.md ou mapas/<tarefa>.md)"
    if qual in ("mapa", "documento"):
        return f"o papel {papel} não altera spec, plano, mockup, mapa nem catálogo"
    if papel == "autor-de-testes" and qual != "teste":
        return "o autor de testes só altera testes, dados e configuração de teste"
    if papel == "implementador" and qual == "teste":
        return "o implementador não altera testes, dados nem configuração de teste"
    return None


def bloqueio():
    dados = json.load(sys.stdin)
    papel = dados.get("agent_type") or ""
    if not papel.startswith("fy-mode:"):
        return 0
    papel = papel.split(":", 1)[1]
    entrada = dados.get("tool_input") or {}
    alvo = entrada.get("file_path") or entrada.get("notebook_path")
    if papel not in PAPEIS or not alvo:
        return 0
    alvo = os.path.realpath(os.path.join(dados.get("cwd") or os.getcwd(), alvo))
    raiz = raiz_git(alvo)
    if raiz:
        rel = os.path.relpath(alvo, raiz)
    else:
        temporarias = {os.path.realpath(p) for p in ("/tmp", tempfile.gettempdir())}
        rascunho = any(alvo.startswith(p + os.sep) for p in temporarias)
        if rascunho and papel in ("autor-de-testes", "implementador"):
            pastas, nome = separar(alvo.lower())
            if not eh_mapa(alvo) and nome not in DOCUMENTOS and not {"mockup", "saidas"} & set(pastas):
                return 0
            rel = "docs/specs/" + nome
        else:
            rel = alvo.lstrip(os.sep)
    motivo = motivo_da_recusa(papel, rel.replace(os.sep, "/"), raiz)
    if motivo:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": (
                f"fy mode: {motivo} ({alvo}). Não contorne por outro caminho nem pelo terminal. "
                "Se a tarefa exige isso, pare e diga ao coordenador o que falta."
            ),
        }}, ensure_ascii=False))
    return 0


def git(projeto, *args):
    return subprocess.run(["git", "-C", projeto, *args], check=True, stdout=subprocess.PIPE).stdout


def eh_pasta(caminho):
    return os.path.isdir(caminho) and not os.path.islink(caminho)


def alterados(projeto):
    """Arquivos diferentes do último commit, incluindo os novos. Pastas são outros repositórios: ficam fora."""
    saida = git(projeto, "status", "--porcelain", "-z", "--no-renames", "-uall")
    nomes = {os.fsdecode(item[3:]) for item in saida.split(b"\0") if item}
    return {n for n in nomes if not n.endswith("/") and not eh_pasta(os.path.join(projeto, n))}


def ignorados(projeto):
    """O que o git já ignorava: se o .gitignore mudar, isso não é arquivo novo do agente."""
    saida = git(projeto, "ls-files", "-o", "-i", "--exclude-standard", "--directory", "-z")
    return [os.fsdecode(n) for n in saida.split(b"\0") if n]


def indice(projeto, rel):
    """O que está preparado para commit: um 'git add' também é mudança."""
    return os.fsdecode(git(projeto, "--literal-pathspecs", "ls-files", "-s", "-z", "--", rel))


def no_ultimo_commit(projeto, rel):
    return bool(git(projeto, "--literal-pathspecs", "ls-tree", "-z", "HEAD", "--", rel))


def registro_de_commits(projeto):
    """Muda com commit, troca de branch, stash ou merge, mesmo que o HEAD volte ao mesmo lugar."""
    def caminho(nome):
        return os.path.join(projeto, os.fsdecode(git(projeto, "rev-parse", "--git-path", nome)).rstrip("\n"))
    logs = caminho("logs/HEAD")
    return [os.path.getsize(logs) if os.path.exists(logs) else 0, os.path.exists(caminho("MERGE_HEAD"))]


def ler(caminho):
    if os.path.islink(caminho):
        return b"link:" + os.fsencode(os.readlink(caminho))
    if os.path.isfile(caminho):
        with open(caminho, "rb") as f:
            return f.read(), bool(os.stat(caminho).st_mode & 0o100)
    return None


def foto(projeto, pasta):
    projeto = os.path.realpath(os.fsdecode(git(projeto, "rev-parse", "--show-toplevel")).rstrip("\n"))
    pasta = os.path.realpath(pasta)
    if pasta == projeto or pasta.startswith(projeto + os.sep):
        sys.exit("A pasta da foto precisa ficar fora do projeto.")
    if os.path.exists(pasta) and os.listdir(pasta):
        sys.exit("A pasta da foto já tem conteúdo. Use uma pasta nova para cada agente.")
    tem_commit = subprocess.run(["git", "-C", projeto, "rev-parse", "-q", "--verify", "HEAD"],
                                stdout=subprocess.PIPE).stdout.decode().strip()
    if not tem_commit:
        sys.exit("O projeto ainda não tem nenhum commit. Faça o primeiro antes de lançar agentes.")
    os.makedirs(os.path.join(pasta, "arquivos"), exist_ok=True)
    sujos = {}
    for i, rel in enumerate(sorted(alterados(projeto))):
        origem = os.path.join(projeto, rel)
        copia = None
        if os.path.lexists(origem):
            copia = str(i)
            shutil.copy2(origem, os.path.join(pasta, "arquivos", copia), follow_symlinks=False)
        sujos[rel] = {"copia": copia, "indice": indice(projeto, rel)}
    dados = {"projeto": projeto, "commit": tem_commit, "registro": registro_de_commits(projeto), "sujos": sujos,
             "ignorados": ignorados(projeto)}
    with open(os.path.join(pasta, "foto.json"), "w", encoding="utf-8") as f:
        json.dump(dados, f)
    print(f"Foto tirada: {projeto}")
    return 0


def comparar(papel, pasta):
    if papel not in PAPEIS:
        sys.exit("Papel desconhecido. Use um destes: " + ", ".join(sorted(PAPEIS)))
    with open(os.path.join(pasta, "foto.json"), encoding="utf-8") as f:
        antes = json.load(f)
    projeto = antes["projeto"]
    agora = git(projeto, "rev-parse", "HEAD").decode().strip()
    mudou_historico = agora != antes["commit"] or registro_de_commits(projeto) != antes["registro"]
    candidatos = alterados(projeto) | set(antes["sujos"])
    if agora != antes["commit"]:
        nomes = git(projeto, "diff", "--name-only", "-z", "--no-renames", antes["commit"], "HEAD")
        candidatos |= {os.fsdecode(n) for n in nomes.split(b"\0") if n}
    mudancas = []
    for rel in sorted(candidatos):
        if eh_residuo(rel):
            continue
        era = antes["sujos"].get(rel)
        if not era and any(rel == i or (i.endswith("/") and rel.startswith(i)) for i in antes["ignorados"]):
            continue
        if era:
            conteudo = ler(os.path.join(pasta, "arquivos", era["copia"])) if era["copia"] is not None else None
            if conteudo == ler(os.path.join(projeto, rel)) and era["indice"] == indice(projeto, rel):
                continue
        mudancas.append((rel, motivo_da_recusa(papel, rel, projeto)))
    return antes, mudou_historico, mudancas


def onde_estava(antes, pasta, rel):
    era = antes["sujos"].get(rel)
    if era and era["copia"] is not None:
        return "conteúdo de antes: " + os.path.join(pasta, "arquivos", era["copia"])
    if not era and no_ultimo_commit(antes["projeto"], rel):
        return "conteúdo de antes: o do último commit"
    return "não existia antes"


def conferir(papel, pasta):
    antes, mudou_historico, mudancas = comparar(papel, os.path.realpath(pasta))
    for rel, motivo in mudancas:
        if motivo:
            print(f"VIOLAÇÃO  {rel}: {motivo}\n          {onde_estava(antes, os.path.realpath(pasta), rel)}")
        else:
            print(f"ok        {rel}")
    if mudou_historico:
        print("VIOLAÇÃO  o histórico do git mudou (commit, branch, stash ou merge); isso é só do coordenador")
    if not mudancas and not mudou_historico:
        print("Nenhum arquivo mudou.")
    return 1 if mudou_historico or any(m for _, m in mudancas) else 0


def main(args):
    if args == ["bloqueio"]:
        return bloqueio()
    if len(args) == 3 and args[0] in ("foto", "conferir"):
        return {"foto": foto, "conferir": conferir}[args[0]](args[1], args[2])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
