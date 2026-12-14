# Avaliação: compara a saída das ferramentas com o gabarito de cada exemplo.
import json
from pathlib import Path

from control_coupling import run_control_analysis

EXAMPLES = Path("exemplos_acoplamento")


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


if __name__ == "__main__":
    total = errors = missing = 0
    total_outside = found_outside = 0
    for example in sorted(EXAMPLES.glob("ex*")):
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
    print(f"\nFora do escopo de controle: {found_outside} de {total_outside} encontrados (limitação declarada)\n")