"""Funcoes compartilhadas pelos scripts do pipeline.

Monta um diretorio de trabalho isolado por (implementacao, suite) e executa
pytest, coverage e mutmut sobre ele.
"""
from __future__ import annotations

import ast
import json
import os
import re
import signal
import shutil
import subprocess
import tempfile
from pathlib import Path

# PIPELINE_RAIZ permite rodar sobre outro diretorio com o mesmo layout
# (ex.: o piloto arquivado em arquivo/piloto-2026-09-sintetico).
RAIZ = Path(os.environ.get("PIPELINE_RAIZ") or Path(__file__).resolve().parent.parent).resolve()
CORPUS = RAIZ / "corpus"
SUITES = RAIZ / "suites_geradas"
RESULTADOS = RAIZ / "resultados"

SETUP_CFG = """[mutmut]
source_paths=codigo/
pytest_add_cli_args_test_selection=tests/
"""


def montar_workdir(impl: Path, suites: list[Path], destino: Path | None = None) -> Path:
    """Cria um projeto minimo: codigo/alvo.py + tests/ + setup.cfg."""
    destino = destino or Path(tempfile.mkdtemp(prefix="oag_"))
    (destino / "codigo").mkdir(parents=True, exist_ok=True)
    (destino / "tests").mkdir(parents=True, exist_ok=True)
    (destino / "codigo" / "__init__.py").write_text("")
    shutil.copy(impl, destino / "codigo" / "alvo.py")
    for i, s in enumerate(suites):
        shutil.copy(s, destino / "tests" / f"test_s{i}.py")
    (destino / "setup.cfg").write_text(SETUP_CFG)
    return destino


def metricas_estaticas(suite: Path) -> dict:
    """Numero de funcoes de teste e de asercoes -- o controle de tamanho."""
    arvore = ast.parse(suite.read_text())
    testes = [n for n in ast.walk(arvore)
              if isinstance(n, ast.FunctionDef) and n.name.startswith("test")]
    assercoes = [n for n in ast.walk(arvore) if isinstance(n, ast.Assert)]
    return {"n_testes": len(testes), "n_assercoes": len(assercoes)}


def executar(cmd: list[str], cwd: Path, timeout: int) -> tuple[int | None, str]:
    """Roda cmd em subprocesso, em sessao propria. Se passar de `timeout`
    segundos, mata o grupo de processos inteiro (inclui workers do mutmut) e
    devolve codigo None. Codigo de submissao e de suite e nao confiavel."""
    proc = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True,
                            start_new_session=True)
    try:
        saida, _ = proc.communicate(timeout=timeout)
        return proc.returncode, saida
    except subprocess.TimeoutExpired:
        os.killpg(proc.pid, signal.SIGKILL)
        saida, _ = proc.communicate()
        return None, (saida or "") + f"\n[TEMPO ESGOTADO apos {timeout}s]"


def rodar_pytest(workdir: Path, timeout: int = 120) -> dict:
    """Executa a suite. Retorna se passou, quantos testes e quantos falharam.
    Tempo esgotado => codigo_saida None, estourou_tempo True, executavel False
    (a execucao conta como reprovada, nao como aprovada)."""
    codigo, saida = executar(
        ["python", "-m", "pytest", "tests/", "-q", "--no-header", "-p", "no:cacheprovider"],
        workdir, timeout)
    passou = re.search(r"(\d+) passed", saida)
    falhou = re.search(r"(\d+) failed", saida)
    erro = re.search(r"(\d+) error", saida)
    return {
        "codigo_saida": codigo,
        "estourou_tempo": codigo is None,
        "passaram": int(passou.group(1)) if passou else 0,
        "falharam": int(falhou.group(1)) if falhou else 0,
        "erros": int(erro.group(1)) if erro else 0,
        "executavel": codigo in (0, 1) and not erro,
        "saida": saida[-400:],
    }


def rodar_cobertura(workdir: Path, timeout: int = 120) -> dict:
    """Cobertura de linha e de ramo da suite sobre codigo/alvo.py."""
    executar(["python", "-m", "coverage", "run", "--branch", "--source=codigo",
              "-m", "pytest", "tests/", "-q", "-p", "no:cacheprovider"],
             workdir, timeout)
    executar(["python", "-m", "coverage", "json", "-o", "cov.json"], workdir, timeout)
    arq = workdir / "cov.json"
    if not arq.exists():
        return {"cobertura_linha": None, "cobertura_ramo": None}
    dados = json.loads(arq.read_text())["totals"]
    return {
        "cobertura_linha": dados.get("percent_covered"),
        "cobertura_ramo": (100.0 * dados["covered_branches"] / dados["num_branches"]
                           if dados.get("num_branches") else None),
    }


def rodar_mutmut(workdir: Path, timeout: int = 900) -> dict:
    """Roda mutmut e devolve total de mutantes, sobreviventes e mutation score."""
    codigo_run, _ = executar(["mutmut", "run"], workdir, timeout)
    if codigo_run is None:
        # mutmut interrompido: resultado parcial nao e comparavel -> sem score
        return {"mutantes_total": None, "mutantes_sobreviventes": None,
                "mutation_score": None}

    gerado = workdir / "mutants" / "codigo" / "alvo.py"
    total = 0
    if gerado.exists():
        total = len(set(re.findall(r"__mutmut_(\d+)\b", gerado.read_text())))

    _, saida_results = executar(["mutmut", "results"], workdir, 120)
    sobreviventes = len(re.findall(r":\s*survived", saida_results))

    score = 100.0 * (total - sobreviventes) / total if total else None
    return {"mutantes_total": total, "mutantes_sobreviventes": sobreviventes,
            "mutation_score": score}


def listar_suites(exercicio: str) -> list[tuple[str, str, Path]]:
    """Suites de UM exercicio: suites_geradas/<exercicio>/<modelo>/runN.py.
    Retorna [(modelo, execucao, caminho), ...]."""
    saida = []
    base = SUITES / exercicio
    if not base.is_dir():
        return saida
    for modelo_dir in sorted(base.iterdir()):
        if modelo_dir.is_dir():
            for suite in sorted(modelo_dir.glob("*.py")):
                saida.append((modelo_dir.name, suite.stem, suite))
    return saida


def listar_exercicios() -> list[Path]:
    return sorted(p for p in CORPUS.iterdir() if p.is_dir())
