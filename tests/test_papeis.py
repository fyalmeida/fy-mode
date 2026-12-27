"""Testes de scripts/papeis.py, chamado pela linha de comando.

Cada teste cria um repositório git de exemplo em pasta temporária, apagada no fim.

Rodar, a partir da raiz do projeto:
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p 'test_papeis.py' -v
"""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SCRIPT = RAIZ / "scripts" / "papeis.py"

CODIGO = "src/a.py"
TESTE = "tests/test_a.py"
MAPA = "docs/x/mapas/1.md"
SPEC = "docs/specs/x/spec.md"
CONTEXTO = "mockup/contexto.md"
AVALIACAO = "mockup/avaliacao.md"
IMAGEM = "mockup/tela.png"
TELA = "mockup/tela.html"

# A configuração de git da máquina não entra nos repositórios de exemplo.
AMBIENTE = {
    **{nome: valor for nome, valor in os.environ.items() if not nome.startswith("GIT_")},
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_NOSYSTEM": "1",
    "GIT_AUTHOR_NAME": "Teste",
    "GIT_AUTHOR_EMAIL": "teste@example.org",
    "GIT_COMMITTER_NAME": "Teste",
    "GIT_COMMITTER_EMAIL": "teste@example.org",
    "PYTHONDONTWRITEBYTECODE": "1",
    "PYTHONIOENCODING": "utf-8",
}


class CasoComProjeto(unittest.TestCase):
    def setUp(self):
        temporaria = tempfile.TemporaryDirectory()
        self.addCleanup(temporaria.cleanup)
        base = Path(temporaria.name).resolve()
        self.projeto = base / "projeto"
        self.foto = base / "foto"
        self.projeto.mkdir()
        for arquivo in (CODIGO, TESTE, MAPA, SPEC, CONTEXTO, IMAGEM, TELA):
            self.escrever(arquivo, "antes\n")
        self.git("init", "--quiet")
        self.git("add", ".")
        self.git("commit", "--quiet", "-m", "inicio")

    def escrever(self, arquivo, conteudo):
        caminho = self.projeto / arquivo
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(conteudo, encoding="utf-8")

    def git(self, *args):
        subprocess.run(
            ["git", *args], cwd=self.projeto, env=AMBIENTE, check=True, capture_output=True
        )

    def papeis(self, *args, entrada=""):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *map(str, args)],
            input=entrada,
            cwd=self.projeto,
            env=AMBIENTE,
            capture_output=True,
            encoding="utf-8",
        )

    def bloqueio(self, agente, caminho, campo="file_path"):
        pedido = {"agent_type": agente, "cwd": str(self.projeto), "tool_input": {campo: str(caminho)}}
        resultado = self.papeis("bloqueio", entrada=json.dumps(pedido))
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        return resultado.stdout

    def assert_edicao_aceita(self, papel, arquivo):
        saida = self.bloqueio(f"fy-mode:{papel}", self.projeto / arquivo)
        self.assertEqual(saida, "", f"{papel} deveria poder editar {arquivo}")

    def assert_edicao_recusada(self, papel, arquivo, campo="file_path", relativo=False):
        caminho = arquivo if relativo else self.projeto / arquivo
        saida = self.bloqueio(f"fy-mode:{papel}", caminho, campo)
        self.assertNotEqual(saida, "", f"{papel} não deveria poder editar {arquivo}")
        resposta = json.loads(saida)["hookSpecificOutput"]
        self.assertEqual(resposta["hookEventName"], "PreToolUse")
        self.assertEqual(resposta["permissionDecision"], "deny")
        self.assertTrue(resposta["permissionDecisionReason"].strip())

    def tirar_foto(self):
        resultado = self.papeis("foto", self.projeto, self.foto)
        self.assertEqual(resultado.returncode, 0, resultado.stderr)

    def assert_conferencia_aceita(self, papel, arquivo):
        self.tirar_foto()
        self.escrever(arquivo, "depois\n")
        resultado = self.papeis("conferir", papel, self.foto)
        self.assertEqual(resultado.returncode, 0, resultado.stdout + resultado.stderr)
        self.assertRegex(resultado.stdout, rf"(?m)^ok\s+{arquivo}$")
        self.assertNotIn("VIOLAÇÃO", resultado.stdout)

    def assert_conferencia_recusada(self, papel, arquivo):
        self.tirar_foto()
        self.escrever(arquivo, "depois\n")
        resultado = self.papeis("conferir", papel, self.foto)
        self.assertRegex(
            resultado.stdout,
            rf"(?m)^VIOLAÇÃO\s+{arquivo}: \S",
            f"saída de erro: {resultado.stderr}",
        )
        self.assertEqual(resultado.returncode, 1)


class AvaliadorDeTela(CasoComProjeto):
    """Papel novo: só lê (M5, regras 2 e 12)."""

    PAPEL = "avaliador-de-tela"

    def test_bloqueio_recusa_codigo(self):
        self.assert_edicao_recusada(self.PAPEL, CODIGO)

    def test_bloqueio_recusa_teste(self):
        self.assert_edicao_recusada(self.PAPEL, TESTE)

    def test_bloqueio_recusa_mapa_e_spec(self):
        for arquivo in (MAPA, SPEC):
            with self.subTest(arquivo=arquivo):
                self.assert_edicao_recusada(self.PAPEL, arquivo)

    def test_bloqueio_recusa_os_arquivos_do_mockup(self):
        for arquivo in (CONTEXTO, AVALIACAO, IMAGEM, TELA):
            with self.subTest(arquivo=arquivo):
                self.assert_edicao_recusada(self.PAPEL, arquivo)

    def test_bloqueio_recusa_arquivo_novo(self):
        self.assert_edicao_recusada(self.PAPEL, "parecer.md")

    def test_bloqueio_recusa_caminho_relativo(self):
        self.assert_edicao_recusada(self.PAPEL, CODIGO, relativo=True)

    def test_bloqueio_recusa_notebook(self):
        self.assert_edicao_recusada(self.PAPEL, "src/a.ipynb", campo="notebook_path")

    def test_conferir_aceita_quando_nada_mudou(self):
        self.tirar_foto()
        resultado = self.papeis("conferir", self.PAPEL, self.foto)
        self.assertEqual(resultado.returncode, 0, resultado.stdout + resultado.stderr)
        self.assertIn("Nenhum arquivo mudou.", resultado.stdout)

    def test_conferir_acusa_codigo_alterado(self):
        self.assert_conferencia_recusada(self.PAPEL, CODIGO)

    def test_conferir_acusa_mockup_alterado(self):
        self.assert_conferencia_recusada(self.PAPEL, TELA)

    def test_conferir_acusa_commit(self):
        self.tirar_foto()
        self.git("commit", "--quiet", "--allow-empty", "-m", "commit do avaliador")
        resultado = self.papeis("conferir", self.PAPEL, self.foto)
        self.assertIn("VIOLAÇÃO", resultado.stdout, f"saída de erro: {resultado.stderr}")
        self.assertEqual(resultado.returncode, 1)

    def test_aparece_na_lista_de_papeis_conhecidos(self):
        self.tirar_foto()
        resultado = self.papeis("conferir", "papel-inventado", self.foto)
        self.assertEqual(resultado.returncode, 1)
        self.assertIn(self.PAPEL, resultado.stderr)

    def test_arquivo_do_papel_tem_modelo_esforco_e_ferramentas_de_leitura(self):
        arquivo = RAIZ / "agents" / f"{self.PAPEL}.md"
        self.assertTrue(arquivo.is_file(), f"o papel ainda não existe: agents/{self.PAPEL}.md")
        cabecalho = arquivo.read_text(encoding="utf-8").split("---")[1]
        campos = dict(
            (parte.strip() for parte in linha.split(":", 1))
            for linha in cabecalho.splitlines()
            if ":" in linha
        )
        self.assertEqual(campos.get("name"), self.PAPEL)
        self.assertEqual(campos.get("model"), "opus")
        self.assertEqual(campos.get("effort"), "medium")
        ferramentas = {nome.strip() for nome in campos.get("tools", "").split(",")}
        self.assertEqual(ferramentas, {"Read", "Grep", "Glob"})


class PapeisQueJaExistem(CasoComProjeto):
    """Os sete papéis de hoje continuam com as mesmas permissões."""

    SO_LEEM = ("revisor", "auditor", "especialista-de-testes", "analista-de-premissa")

    def test_bloqueio_recusa_tudo_a_quem_so_le(self):
        for papel in self.SO_LEEM:
            for arquivo in (CODIGO, TESTE, MAPA, SPEC, TELA):
                with self.subTest(papel=papel, arquivo=arquivo):
                    self.assert_edicao_recusada(papel, arquivo)

    def test_bloqueio_mapeador(self):
        for arquivo in (MAPA, "docs/x/mapa.md"):
            with self.subTest(aceita=arquivo):
                self.assert_edicao_aceita("mapeador", arquivo)
        for arquivo in (CODIGO, TESTE, SPEC):
            with self.subTest(recusa=arquivo):
                self.assert_edicao_recusada("mapeador", arquivo)

    def test_bloqueio_autor_de_testes(self):
        self.assert_edicao_aceita("autor-de-testes", TESTE)
        for arquivo in (CODIGO, MAPA, SPEC):
            with self.subTest(recusa=arquivo):
                self.assert_edicao_recusada("autor-de-testes", arquivo)

    def test_bloqueio_implementador(self):
        for arquivo in (CODIGO, "README.md"):
            with self.subTest(aceita=arquivo):
                self.assert_edicao_aceita("implementador", arquivo)
        for arquivo in (TESTE, MAPA, SPEC, CONTEXTO, TELA):
            with self.subTest(recusa=arquivo):
                self.assert_edicao_recusada("implementador", arquivo)

    def test_bloqueio_ignora_quem_nao_e_papel_do_plugin(self):
        for agente in ("general-purpose", "fy-mode:papel-inventado"):
            with self.subTest(agente=agente):
                self.assertEqual(self.bloqueio(agente, self.projeto / CODIGO), "")

    def test_conferir_revisor_recusa_codigo(self):
        self.assert_conferencia_recusada("revisor", CODIGO)

    def test_conferir_auditor_recusa_codigo(self):
        self.assert_conferencia_recusada("auditor", CODIGO)

    def test_conferir_especialista_de_testes_recusa_teste(self):
        self.assert_conferencia_recusada("especialista-de-testes", TESTE)

    def test_conferir_analista_de_premissa_recusa_codigo(self):
        self.assert_conferencia_recusada("analista-de-premissa", CODIGO)

    def test_conferir_mapeador_aceita_mapa(self):
        self.assert_conferencia_aceita("mapeador", MAPA)

    def test_conferir_mapeador_recusa_codigo(self):
        self.assert_conferencia_recusada("mapeador", CODIGO)

    def test_conferir_autor_de_testes_aceita_teste(self):
        self.assert_conferencia_aceita("autor-de-testes", TESTE)

    def test_conferir_autor_de_testes_recusa_codigo(self):
        self.assert_conferencia_recusada("autor-de-testes", CODIGO)

    def test_conferir_implementador_aceita_codigo(self):
        self.assert_conferencia_aceita("implementador", CODIGO)

    def test_conferir_implementador_recusa_teste(self):
        self.assert_conferencia_recusada("implementador", TESTE)


class RegistroDasTrocas(CasoComProjeto):
    """`trocas.md` tem a mesma proteção de `achados.md` (caso C3 do catálogo)."""

    NOMES = ("achados.md", "trocas.md")
    PASTAS = ("bugs/42", "docs/x", "docs/specs/x", "tests/bugs/42")

    def assert_bloqueio_nas_pastas(self, papel):
        # Em ajuste pequeno, os documentos ficam numa pasta temporária, fora do projeto.
        pastas = [self.projeto, *(self.projeto / p for p in self.PASTAS), self.projeto.parent / "ajuste"]
        for pasta in pastas:
            for nome in self.NOMES:
                with self.subTest(pasta=str(pasta.relative_to(self.projeto.parent)), nome=nome):
                    self.assert_edicao_recusada(papel, pasta / nome)

    def assert_conferencia_nas_pastas(self, papel):
        arquivos = [f"{pasta}{nome}" for pasta in ("", *(f"{p}/" for p in self.PASTAS)) for nome in self.NOMES]
        for arquivo in arquivos:
            self.escrever(arquivo, "antes\n")
        self.tirar_foto()
        for arquivo in arquivos:
            self.escrever(arquivo, "depois\n")
        resultado = self.papeis("conferir", papel, self.foto)
        self.assertEqual(resultado.returncode, 1, resultado.stdout + resultado.stderr)
        for arquivo in arquivos:
            with self.subTest(arquivo=arquivo):
                self.assertRegex(resultado.stdout, rf"(?m)^VIOLAÇÃO\s+{arquivo}: \S")

    def test_bloqueio_recusa_ao_autor_de_testes(self):
        self.assert_bloqueio_nas_pastas("autor-de-testes")

    def test_bloqueio_recusa_ao_implementador(self):
        self.assert_bloqueio_nas_pastas("implementador")

    def test_conferir_acusa_o_autor_de_testes(self):
        self.assert_conferencia_nas_pastas("autor-de-testes")

    def test_conferir_acusa_o_implementador(self):
        self.assert_conferencia_nas_pastas("implementador")


if __name__ == "__main__":
    unittest.main()
