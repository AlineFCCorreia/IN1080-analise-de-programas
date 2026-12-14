import json
import shutil
from pathlib import Path
import os
import subprocess
import sys
import time
from control_coupling import run_control_analysis

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "_instrumentado"
ANALYSER = Path(__file__).resolve().parent      # a pasta analisador/, onde está o dynamic_calls.py
ANALYSIS = "dynamic_calls.DynamicCalls"           # arquivo.Classe
FOLDERS = [ROOT / "exemplos_acoplamento", ROOT / "exemplos_gerados"]

def is_example(path):
    """Uma pasta é um exemplo se tem como ser executada: testes ou gabarito."""
    has_tests = list(path.glob("test_*.py")) or list(path.glob("tests/test_*.py"))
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

def write_suite(dest):
    """Escreve o _suite.py: com o pytest, se houver testes; senão, com o gabarito."""
    if list(dest.rglob("test_*.py")):                              # 1. há arquivos de teste
        code = 'import pytest\npytest.main(["-q", "-p", "no:cacheprovider", "."])\n'
        source = "pytest"

    elif (dest / "gabarito.json").exists():                       # 2. há gabarito
        gabarito = json.loads((dest / "gabarito.json").read_text(encoding="utf-8"))
        entry_module = gabarito["entrada"].rsplit(".", 1)[0]
        lines = [f"import {entry_module} as _m"]
        for case in gabarito["suite"]:
            lines.append(f"_m.{case}")
        code = "\n".join(lines) + "\n"
        source = "gabarito"

    else:                                                         # 3. nada
        raise SystemExit(f"{dest.name}: sem test_*.py nem gabarito.json, não há o que executar")

    (dest / "_suite.py").write_text(code, encoding="utf-8")
    return source


def prepare(example):
    """Copia o exemplo para _instrumentado/<nome> e escreve o _suite.py."""
    dest = WORK / example.name
    if dest.exists():
        remove_folder(dest)
    shutil.copytree(example, dest, ignore=shutil.ignore_patterns("__pycache__"))
    write_suite(dest)
    return dest


def run_dynapyt(dest):
    """Instrumenta a cópia, roda a suíte e devolve os pares que aconteceram."""
    dest = dest.resolve()
    output = dest / "_pairs.json"
    env = dict(os.environ,
               PYTHONPATH=str(ANALYSER),        # para o DynaPyt achar o dynamic_calls.py
               ROOT=str(dest),                    # a raiz do exemplo (para o module_name)
               OUTPUT=str(output))                   # onde a análise grava o JSON

    # 1. instrumentar cada .py do exemplo (menos o _suite.py)
    for file in dest.rglob("*.py"):
        if file.name != "_suite.py" and not file.name.startswith("test_"):
            subprocess.run([sys.executable, "-m", "dynapyt.instrument.instrument",
                            "--files", str(file), "--analysis", ANALYSIS],
                           env=env, capture_output=True)

    # 2. rodar a suíte com a análise
    subprocess.run([sys.executable, "-m", "dynapyt.run_analysis",
                    "--entry", "_suite.py", "--analysis", ANALYSIS],
                   cwd=dest, env=env, capture_output=True)

    # 3. ler o  resultado da análise
    return json.loads(output.read_text(encoding="utf-8"))


def coverage(example):
    """Cobertura de controle: quais pares estáticos a suíte exercitou."""
    static = set(run_control_analysis(example))               # {(de, para), ...}

    dest = prepare(example)
    dynamic = {(p["from"], p["to"]) for p in run_dynapyt(dest)}

    covered = static & dynamic                              # os pares que estão nos DOIS
    not_covered = static - dynamic                          # estáticos que NÃO aconteceram
    return covered, not_covered

def report(example):
    """Imprime a cobertura de um exemplo e devolve (cobertos, total)."""
    covered, not_covered = coverage(example)
    n = len(covered) + len(not_covered)
    if n == 0:
        return 0, 0                                     # projeto sem pares estáticos
    percent = 100 * len(covered) / n
    print(f"{example.name:34} {len(covered)}/{n}  ({percent:.0f}%)")
    for de, para in sorted(not_covered):
        print(f"    não coberto: {de} -> {para}")
    return len(covered), n

def report_folder(folder):
    """Roda em todos os exemplos de uma pasta e imprime o total."""
    if not folder.is_dir():
        print(f"pasta não encontrada: {folder.name}")
        return
    print(f"\n======= PASTA: {folder.name} =======")
    total_covered = total_static = 0
    for example in sorted(d for d in folder.iterdir() if d.is_dir() and is_example(d)):
        covered_count, pairs_count = report(example)
        total_covered += covered_count
        total_static += pairs_count
    if total_static:
        print(f"\nTotal: {total_covered}/{total_static} pares cobertos "
              f"({100 * total_covered / total_static:.0f}%)")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    
    if len(sys.argv) == 2:
        path = Path(sys.argv[1])
        if is_example(path):                        # é um exemplo       # é um exemplo
            report(path)
        else:                                        # é uma pasta de exemplos
            report_folder(path)
    else:                                            # nada indicado: as duas pastas
        for folder in FOLDERS:
            report_folder(folder)