
from pathlib import Path
import sys
from control_coupling import run_control_analysis
from run_instrumentation import prepare, run_dynapyt, is_example


ROOT = Path(__file__).resolve().parent.parent
ANALYSIS = "dynamic_calls.DynamicCalls"           
FOLDERS = [ROOT / "exemplos_acoplamento", ROOT / "exemplos_gerados"]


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