# Avaliação: compara a saída das ferramentas com o gabarito de cada exemplo.
import json
from pathlib import Path
import sys

from control_coupling import run_control_analysis
from control_coverage import coverage

ROOT = Path(__file__).resolve().parent.parent       # a raiz do repo
FOLDERS = [ROOT / "exemplos_acoplamento", ROOT / "exemplos_gerados"]

# EXAMPLES = Path("exemplos_acoplamento")


def load_gabarito(example):
    return json.loads((example / "gabarito.json").read_text(encoding="utf-8"))


def evaluate_coupling(example):
    """Pares estáticos × campo "controle" do gabarito."""
    gabarito = load_gabarito(example)
    expected = {(c["de"], c["para"]) for c in gabarito["controle"] if c["escopo"] == "dentro"}
    outside = {(c["de"], c["para"]) for c in gabarito["controle"] if c["escopo"] == "fora"}
    found = set(run_control_analysis(example))

    false_negatives = expected - found       # esperados que não foram achados
    false_positives = found - expected - outside       # achados que não eram esperados
    outside_found = found & outside          # fora do escopo que o analisador achou
    return expected, false_negatives, false_positives, outside, outside_found



def evaluate_coverage(example):
    """Pares cobertos pela ferramenta × campo "coberto" do gabarito."""
    gabarito = load_gabarito(example)
    expected = {(c["de"], c["para"]) for c in gabarito["controle"]
                if c["escopo"] == "dentro" and c["coberto"]}
    covered, not_covered = coverage(example)

    false_negatives = expected - covered      # o gabarito diz coberto, a ferramenta diz que não
    false_positives = covered - expected      # a ferramenta diz coberto, o gabarito diz que não
    return expected, false_negatives, false_positives



if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for folder in FOLDERS:
        examples = sorted(g.parent for g in folder.glob("*/gabarito.json"))
        print(f"\n===== PASTA: {folder.name} ({len(examples)} exemplos) =====")
        print(f"\n------- Acoplamento de controle -------")
        total = errors = missing = 0
        total_outside = found_outside = 0
        for example in examples:
            expected, fn, fp, outside, outside_found = evaluate_coupling(example)
            total += len(expected)
            missing += len(fn)
            errors += len(fn) + len(fp)
            total_outside += len(outside)
            found_outside += len(outside_found)
            status = "ok" if not fn and not fp else "ERRO"
            print(f"{example.name:34} {status}")
            for de, para in sorted(fn):
                print(f"    faltou:  {de} -> {para}")
            for de, para in sorted(fp):
                print(f"    sobrou:  {de} -> {para}")
        print(f"\nAcoplamento de controle: {total - missing} de {total} pares esperados encontrados, {errors} erros")
        print(f"Fora do escopo de controle: {found_outside} de {total_outside} encontrados (limitação declarada)\n")

        print("\n------- Cobertura de controle -------")
        total = errors = missing = 0
        examples = sorted(g.parent for g in folder.glob("*/gabarito.json"))
        for example in examples:
            expected, fn, fp = evaluate_coverage(example)
            total += len(expected)
            missing += len(fn)
            errors += len(fn) + len(fp)
            status = "ok" if not fn and not fp else "ERRO"
            print(f"{example.name:34} {status}")
            for de, para in sorted(fn):
                print(f"    faltou:  {de} -> {para}")
            for de, para in sorted(fp):
                print(f"    sobrou:  {de} -> {para}") 
        print(f"\nCobertura de controle: {total - missing} de {total} pares cobertos identificados, {errors} erros")