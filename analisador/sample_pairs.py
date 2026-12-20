# Sorteia pares de dados de um resultado do estudo de caso para conferir à mão.
# Sorteio estratificado por tipo, com semente fixa (reprodutível).
# Uso: python analisador/sample_pairs.py resultados/<projeto>.json <pasta_do_projeto> [--semente N]
import argparse
import json
import random
import sys
from pathlib import Path

QUANTOS = {"parametro": 8, "retorno": 8, "global": None}   # None = todos


def source_line(location, project):
    """'fire.core.Fire:L115' -> (arquivo, 115, texto da linha), procurando o módulo pelo prefixo mais longo."""
    name, line = location.rsplit(":L", 1)
    parts = name.split(".")
    for i in range(len(parts), 0, -1):
        path = project.joinpath(*parts[:i]).with_suffix(".py")
        if path.exists():
            text = path.read_text(encoding="utf-8").splitlines()[int(line) - 1].strip()
            return path.relative_to(project).as_posix(), int(line), text
    return None, int(line), "?"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = argparse.ArgumentParser(description="Sorteia pares de dados para conferência manual")
    args.add_argument("resultado", help="resultados/<projeto>.json")
    args.add_argument("projeto", help="pasta do projeto (para mostrar as linhas de código)")
    args.add_argument("--semente", type=int, default=42)
    args = args.parse_args()
    result = Path(args.resultado)
    project = Path(args.projeto).resolve()
    data = json.loads(result.read_text(encoding="utf-8"))["dados"]

    random.seed(args.semente)
    lines = [f"# Amostra de pares de dados ({result.stem}, semente {args.semente})", "",
             "Veredito: **V** (verdadeiro: a definição chega ao uso por um caminho viável), "
             "**F** (falso, com a causa) ou **?** (depende de entrada).", ""]
    for tipo, n in QUANTOS.items():
        pairs = sorted(tuple(d) for d in data if d[0] == tipo)
        chosen = pairs if n is None or n >= len(pairs) else sorted(random.sample(pairs, n))
        lines += [f"## {tipo} ({len(chosen)} de {len(pairs)})", ""]
        for k, (_, var, d, u) in enumerate(chosen, 1):
            lines.append(f"### {tipo[0].upper()}{k}. `{var}`: {d} → {u}")
            for label, loc in (("def", d), ("uso", u)):
                file, line, text = source_line(loc, project)
                lines.append(f"- {label} `{file}:{line}`: `{text}`")
            lines += ["- veredito: ", "- causa / observação: ", ""]

    out = result.with_name(f"{result.stem}_amostra.md")
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"Amostra salva em {out}")


if __name__ == "__main__":
    main()