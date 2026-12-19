# Roda o DynaPyt numa cópia do exemplo: copia, escreve a suíte, instrumenta e executa.
# Serve à cobertura de controle (control_coverage.py) e à de dados (data_coverage.py).
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path
from utils import is_test_file


ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "_instrumentado"
ANALYSER = Path(__file__).resolve().parent      # a pasta analisador/, onde estão as análises do DynaPyt
ANALYSIS = "dynamic_calls.DynamicCalls"           # análise padrão (controle)

IGNORE = shutil.ignore_patterns("__pycache__", ".venv", "venv", "env", ".git", ".tox",
                                "build", "dist", "*.egg-info", "node_modules")


def is_example(path):
    """Uma pasta é um exemplo se tem como ser executada: testes ou gabarito."""
    has_tests = any(path.glob("test_*.py")) or any(path.glob("*_test.py")) or any(path.glob("tests/*.py"))
    return bool(has_tests) or (path / "gabarito.json").exists()


def remove_folder(path, attempts=5):
    """Apaga uma pasta, tentando de novo se o Windows disser que ela está em uso."""
    for _ in range(attempts - 1):
        try:
            shutil.rmtree(path)
            return
        except PermissionError:
            time.sleep(0.5)                 # espera meio segundo e tenta de novo
    shutil.rmtree(path)                     # última tentativa: se falhar, mostra o erro

def to_module(f, dest):
    """app/sensores.py -> 'app.sensores';  app/__init__.py -> 'app'."""
    parts = f.relative_to(dest).with_suffix("").parts
    if parts[-1] == "__init__":
        parts = parts[:-1]
    return ".".join(parts)

def write_suite(dest):
    """Escreve o _suite.py: com o pytest, se houver testes; senão, com o gabarito."""
    if any(f.name != "conftest.py" and is_test_file(f) for f in dest.rglob("*.py")):     # 1. há arquivos de teste
        code = 'import pytest\npytest.main(["-q", "-p", "no:cacheprovider", "."])\n'
        source = "pytest"

    elif (dest / "gabarito.json").exists():                       # 2. há gabarito
        gabarito = json.loads((dest / "gabarito.json").read_text(encoding="utf-8"))
        entry_module = gabarito["entrada"].rsplit(".", 1)[0]
        modules = sorted(to_module(f, dest) for f in dest.rglob("*.py")
                    if f.name != "_suite.py" and not is_test_file(f))
        modules = [m for m in modules if m]          # um __init__.py na raiz dá "": pula
    
        lines = ["import importlib", f"import {entry_module} as _m"]
        for case in gabarito["suite"]:
            for mod in modules:                                  # cada caso parte do estado inicial
                lines.append(f"importlib.reload(importlib.import_module({mod!r}))")
            lines.append(f"_m.{case}")
        code = "\n".join(lines) + "\n"
        source = "gabarito"

    else:                                                         # 3. nada
        raise SystemExit(f"{dest.name}: sem test_*.py nem gabarito.json, não há o que executar")

    (dest / "_suite.py").write_text(code, encoding="utf-8")
    return source

def write_suite_for(dest, test_file):
    """Escreve _suite_<nome>.py que roda só um arquivo de teste."""
    name = test_file.stem                                    # ex.: "core_test" (de fire/core_test.py)
    rel = test_file.relative_to(dest).as_posix()
    code = f'import pytest\npytest.main(["-q", "-p", "no:cacheprovider", {rel!r}])\n'
    (dest / f"_suite_{name}.py").write_text(code, encoding="utf-8")
    return f"_suite_{name}.py"


def prepare(example):
    """Copia o exemplo para _instrumentado/<nome> e escreve o _suite.py."""
    dest = WORK / example.name
    if dest.exists():
        remove_folder(dest)
    shutil.copytree(example, dest, ignore=IGNORE)    
    write_suite(dest)
    return dest


def run_dynapyt(dest, analysis=ANALYSIS, timeout=600, entry="_suite.py",
                output_name="_result.json", instrument=True):
    """Instrumenta a cópia, roda a suíte e devolve o que a análise registrou.""" 
    dest = dest.resolve()
    output = dest / output_name
    env = dict(os.environ,
               PYTHONPATH=str(ANALYSER),        # para o DynaPyt achar as análises.
               ROOT=str(dest),                    # a raiz do exemplo (para o module_name)
               OUTPUT=str(output))                   # onde a análise grava o JSON

    # 1. instrumentar cada .py do exemplo (menos o _suite)
    if instrument:
        for file in dest.rglob("*.py"):
            if not file.name.startswith("_suite") and not is_test_file(file):
                result = subprocess.run([sys.executable, "-m", "dynapyt.instrument.instrument",
                                        "--files", str(file), "--analysis", analysis],
                                        env=env, capture_output=True, text=True)
                if result.returncode != 0:
                    print(f"    aviso: não consegui instrumentar {file.relative_to(dest)}")
                    print(result.stderr[-1000:])

    # 2. rodar a suíte com a análise
    try:
        result = subprocess.run([sys.executable, "-m", "dynapyt.run_analysis",
                                 "--entry", entry, "--analysis", analysis],
                                cwd=dest, env=env, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        print(f"    aviso: {entry} passou de {timeout}s em {dest.name}")
        return None                                # None = não terminou; [] = terminou sem chamadas
    if result.returncode != 0:                      # erro, ou (com pytest) algum teste falhou
        print(f"    aviso: a suíte terminou com código {result.returncode} em {dest.name}")
        print(result.stderr[-1500:])

    # 3. ler o resultado da análise
    if not output.exists():                          # a análise nem chegou ao fim
        print(f"    aviso: o DynaPyt não gerou resultado em {dest.name}")
        return []
    return json.loads(output.read_text(encoding="utf-8"))