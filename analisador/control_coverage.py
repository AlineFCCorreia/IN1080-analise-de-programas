import json
import shutil
from pathlib import Path
import os
import subprocess
import sys
from control_coupling import run_control_analysis

WORK = Path("_instrumentado")          # já está no .gitignore
ANALYSER = Path(__file__).resolve().parent      # a pasta analisador/, onde está o dynamic_calls.py
ANALYSIS = "dynamic_calls.DynamicCalls"           # arquivo.Classe


def prepare(example):
    """Copia o exemplo para _instrumentado/<nome> e escreve o _suite.py."""
    dest = WORK / example.name
    if dest.exists():
        shutil.rmtree(dest)                                   # começa sempre de uma cópia limpa
    shutil.copytree(example, dest, ignore=shutil.ignore_patterns("__pycache__"))

    gabarito = json.loads((example / "gabarito.json").read_text(encoding="utf-8"))
    entry_module = gabarito["entrada"].rsplit(".", 1)[0]      # "controle.ciclo" -> "controle"
    lines = [f"import {entry_module} as _m"]
    for case in gabarito["suite"]:                            # ["ciclo(True)", "ciclo(False)"]
        lines.append(f"_m.{case}")                             # vira: _m.ciclo(True)
    (dest / "_suite.py").write_text("\n".join(lines) + "\n", encoding="utf-8")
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
        if file.name != "_suite.py":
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


if __name__ == "__main__":
    total_static = total_covered = 0

    for example in sorted(Path("exemplos_acoplamento").glob("ex*")):
        covered, not_covered = coverage(example)
        n = len(covered) + len(not_covered)                   # todos os pares estáticos
        if n == 0:
            continue                                          # exemplo sem pares (ex26)

        percent = 100 * len(covered) / n
        print(f"{example.name:34} {len(covered)}/{n}  ({percent:.0f}%)")
        for de, para in sorted(not_covered):
            print(f"    não coberto: {de} -> {para}")

        total_static += n
        total_covered += len(covered)

    print(f"\nTotal: {total_covered}/{total_static} pares cobertos "
          f"({100 * total_covered / total_static:.0f}%)")