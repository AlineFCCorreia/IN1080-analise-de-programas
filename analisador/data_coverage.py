# Cobertura de acoplamento de dados (por enquanto, só global): LastDef sobre os eventos do DynaPyt.
import sys
from pathlib import Path
from data_coupling import run_data_analysis
from instrumentation import prepare, run_dynapyt, is_example, ROOT

FOLDERS = [ROOT / "exemplos_acoplamento", ROOT / "exemplos_gerados"]

def last_def_pairs(static, events):
    """Pares (variável, última escrita, leitura) que aconteceram nos eventos do DynaPyt (LastDef)."""
    def_var = {d: var for var, d, u in static}      # onde há escrita de global -> qual variável
    use_var = {u: var for var, d, u in static}      # onde há leitura de global -> qual variável

    last_def = {}                                   # variável -> onde foi escrita por último
    dynamic = set()
    for kind, where in events:
        if kind == "write" and where in def_var:
            last_def[def_var[where]] = where          # guarda onde foi a escrita
        elif kind == "read" and where in use_var:
            var = use_var[where]
            if var in last_def:
                dynamic.add((var, last_def[var], where))   # o par: (variável, última escrita, esta leitura)
    return dynamic


def global_coverage(example):
    """Cobertura de dados (global): quais pares estáticos a suíte exercitou. (LastDef)."""
    static = {(var, d, u) for tipo, var, d, u in run_data_analysis(example) if tipo == "global"}
    if not static:
        return set(), set()

    dest = prepare(example)
    events = run_dynapyt(dest, "dynamic_globals.DynamicGlobals")
    dynamic = last_def_pairs(static, events)

    covered = static & dynamic
    not_covered = static - dynamic
    return covered, not_covered

def report(example):
    """Imprime a cobertura de globais de um exemplo e devolve (cobertos, total)."""
    covered, not_covered = global_coverage(example)
    n = len(covered) + len(not_covered)
    if n == 0:
        return 0, 0                                     # sem pares de global: não mostra
    percent = 100 * len(covered) / n
    print(f"{example.name:34} {len(covered)}/{n}  ({percent:.0f}%)")
    for var, d, u in sorted(not_covered):
        print(f"    não coberto: {var:18} {d} -> {u}")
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
        print(f"\nTotal: {total_covered}/{total_static} pares de global cobertos "
              f"({100 * total_covered / total_static:.0f}%)")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) == 2:
        path = Path(sys.argv[1])
        if is_example(path):                        # é um exemplo (ou um projeto com testes)
            report(path)
        else:                                        # é uma pasta de exemplos
            report_folder(path)
    else:                                            # nada indicado: as duas pastas
        for folder in FOLDERS:
            report_folder(folder)
