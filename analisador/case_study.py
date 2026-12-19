# Estudo de caso: roda a ferramenta num projeto real.
# Análise estática na pasta original; DynaPyt numa cópia, um arquivo de teste por vez, em paralelo.
# Uso: python analisador/case_study.py <pasta_do_projeto> [--timeout S] [--paralelo N] [--cobertura controle|globais|completo]
import argparse
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from control_coupling import run_control_analysis
from data_coupling import run_data_analysis
from data_coverage import last_def_pairs
from instrumentation import ROOT, prepare, run_dynapyt, to_module, write_suite_for
from utils import is_test_file


def module_of(name, modules):
    """O módulo do projeto a que um nome pertence (o prefixo mais longo), ou None."""
    found = [m for m in modules if name == m or name.startswith(m + ".") or name.startswith(m + ":")]
    return max(found, key=len) if found else None


def test_suites(dest):
    """Uma suíte por arquivo de teste da cópia."""
    tests = sorted(f for f in dest.rglob("*.py") if is_test_file(f) and f.name != "conftest.py")
    return [write_suite_for(dest, f) for f in tests]


def run_all(dest, suites, analysis, prefix, timeout, paralelo):
    """Roda cada suíte com a análise: a primeira instrumenta a cópia, as outras em paralelo."""
    def run(entry, instrument=False):
        start = time.time()
        name = entry.removeprefix("_suite_").removesuffix(".py")
        result = run_dynapyt(dest, analysis=analysis, timeout=timeout, entry=entry,
                             output_name=f"{prefix}{name}.json", instrument=instrument)
        print(f"    {name:30} {time.time() - start:7.0f}s", flush=True)
        return name, result, time.time() - start

    results = [run(suites[0], instrument=True)]
    with ThreadPoolExecutor(paralelo) as pool:
        results += list(pool.map(run, suites[1:]))
    return results


def control_coverage(project, control, data, timeout, paralelo):
    """Cobertura de controle: roda a suíte com DynaPyt e compara com o estático."""
    dest = prepare(project)
    modules = {to_module(f, dest) for f in dest.rglob("*.py")
               if not f.name.startswith("_suite") and not is_test_file(f)} - {""}
    suites = test_suites(dest)
    print(f"\n{len(suites)} arquivos de teste, {paralelo} por vez, limite de {timeout}s cada")

    results = run_all(dest, suites, "dynamic_calls.DynamicCalls", "_r_", timeout, paralelo)
    dynamic, unfinished = set(), []
    for name, result, seconds in results:
        if result is None:
            unfinished.append(name)
        else:
            dynamic |= {(p["from"], p["to"]) for p in result}

    covered = control & dynamic
    between = {(d, p) for d, p in dynamic
               if module_of(d, modules) and module_of(p, modules)
               and module_of(d, modules) != module_of(p, modules)}
    missed = between - control                         # aconteceram entre módulos, mas o estático não achou

    print(f"\nNão terminaram: {len(unfinished)} {unfinished}")
    print(f"Cobertura de controle: {len(covered)}/{len(control)} ({100 * len(covered) / max(len(control), 1):.0f}%)")
    print(f"Chamadas entre módulos na execução: {len(between)}; não achadas pelo estático: {len(missed)}")
    for d, p in sorted(missed):
        print(f"    {d} -> {p}")

    return {
        "modulos": sorted(modules),
        "controle": sorted(control),
        "dados": sorted(data),
        "cobertos": sorted(covered),
        "nao_cobertos": sorted(control - covered),
        "nao_achados_pelo_estatico": sorted(missed),
        "tempos": {name: round(seconds) for name, _, seconds in results},
        "nao_terminaram": unfinished,
        "globais_cobertos": None,
        "globais_nao_terminaram": [],
    }


def global_coverage(project, data, timeout, paralelo):
    """Cobertura de globais numa cópia nova, instrumentada para escritas e leituras."""
    globals_static = {(var, d, u) for tipo, var, d, u in data if tipo == "global"}
    print(f"\nCobertura de globais ({len(globals_static)} pares)")
    if not globals_static:
        return set(), []
    dest = prepare(project)                            # a instrumentação é própria de cada análise
    suites = test_suites(dest)
    covered, unfinished = set(), []
    for name, events, seconds in run_all(dest, suites, "dynamic_globals.DynamicGlobals", "_g_",
                                         timeout, paralelo):
        if events is None:
            unfinished.append(name)
        else:                                          # LastDef por arquivo de teste (um processo cada)
            covered |= last_def_pairs(globals_static, events) & globals_static
    print(f"Cobertura de globais: {len(covered)}/{len(globals_static)}")
    for var, d, u in sorted(globals_static - covered):
        print(f"    não coberto: {var} {d} -> {u}")
    return covered, unfinished


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = argparse.ArgumentParser(description="Estudo de caso num projeto real")
    args.add_argument("projeto", help="pasta que contém o pacote (ex.: estudo_fire, com estudo_fire/fire/)")
    args.add_argument("--timeout", type=int, default=7200, help="limite por arquivo de teste, em segundos")
    args.add_argument("--paralelo", type=int, default=4, help="quantos arquivos de teste rodam ao mesmo tempo")
    args.add_argument("--cobertura", choices=["controle", "globais", "completo"], default="controle",
                      help="controle (padrão), globais (completa um resultado já salvo) ou completo")
    args = args.parse_args()
    project = Path(args.projeto).resolve()
    out = ROOT / "resultados" / f"{project.name}.json"

    # 1. estático, na pasta original (a cópia vai ser instrumentada)
    start = time.time()
    control = set(run_control_analysis(project))
    data = run_data_analysis(project)
    print(f"Estático ({time.time() - start:.1f}s): {len(control)} pares de controle, {len(data)} de dados")
    for tipo in ("parametro", "retorno", "global"):
        print(f"    {tipo:9} {sum(1 for d in data if d[0] == tipo)}")

    # 2. controle (ou o resultado já salvo)
    if args.cobertura == "globais":
        if not out.exists():
            sys.exit(f"{out} não existe: rode antes com --cobertura controle")
        saved = json.loads(out.read_text(encoding="utf-8"))
    else:
        saved = control_coverage(project, control, data, args.timeout, args.paralelo)

    # 3. globais
    if args.cobertura in ("globais", "completo"):
        covered_g, unfinished_g = global_coverage(project, data, args.timeout, args.paralelo)
        saved["globais_cobertos"] = sorted(covered_g)
        saved["globais_nao_terminaram"] = unfinished_g

    # 4. salvar em resultados/<projeto>.json
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(saved, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"\nResultado salvo em {out}")


if __name__ == "__main__":
    main()