# Diagrama de controle em Graphviz (PDF/PNG), a partir de resultados/<projeto>.json.
# Igual ao diagram.py (cada seta mostra cobertos/total, com a cor da cobertura), mas permite
# agrupar um pacote num nó só; os pares internos ao grupo aparecem no rótulo do nó.
# Requer o Graphviz instalado (comando dot).
# Uso: python analisador/diagram_graphviz.py resultados/<projeto>.json [--agrupar PACOTE ...] [--formato pdf|png]
# Ex.: python analisador/diagram_graphviz.py resultados/estudo_fire.json --agrupar fire.console
import argparse
import json
import subprocess
from pathlib import Path

from case_study import module_of
from diagram import RED, color


def group_of(module, groups):
    """O grupo a que o módulo pertence (ele mesmo, se não estiver em nenhum)."""
    for g in groups:
        if module == g or module.startswith(g + "."):
            return g
    return module


def short(module, prefix):
    """fire.core -> core, quando todos os módulos estão no mesmo pacote."""
    return module[len(prefix) + 1:] if prefix and module.startswith(prefix + ".") else module


def build(result, groups):
    """Arestas entre nós {(origem, destino): [total, cobertos]} e pares internos de cada grupo."""
    modules = result["modulos"]
    covered = {tuple(p) for p in result["cobertos"]}
    edges, inside = {}, {g: [0, 0] for g in groups}
    for pair in result["controle"]:
        a, b = module_of(pair[0], modules), module_of(pair[1], modules)
        if a is None or b is None or a == b:
            continue
        a, b = group_of(a, groups), group_of(b, groups)
        counter = inside[a] if a == b else edges.setdefault((a, b), [0, 0])
        counter[0] += 1
        counter[1] += tuple(pair) in covered
    return edges, inside


def dot_source(result, groups):
    edges, inside = build(result, groups)
    modules = result["modulos"]
    nodes = sorted({n for e in edges for n in e} | {g for g in groups if inside[g][0]})
    roots = {m.split(".")[0] for m in modules}
    prefix = roots.pop() if len(roots) == 1 else ""
    lines = ["digraph G {",
             " rankdir=LR; nodesep=0.25; ranksep=0.5;",
             ' node [shape=box, style="rounded,filled", fillcolor="#f5f5f5", color="#616161",'
             ' fontname="Helvetica", fontsize=17];',
             ' edge [fontname="Helvetica", fontsize=15, penwidth=1.6, arrowsize=0.7];']
    for n in nodes:
        label = short(n, prefix)
        if n in groups:
            total, cov = inside[n]
            size = sum(1 for m in modules if group_of(m, groups) == n)
            c = color(cov, total)
            fill = ', fillcolor="#ffebee"' if c == RED else ""
            lines.append(f' "{n}" [label="{label}\\n({size} módulos)\\ninternos: {cov}/{total}"{fill},'
                         f' color="{c}", penwidth=1.6];')
        else:
            lines.append(f' "{n}" [label="{label}"];')
    for (a, b), (total, cov) in sorted(edges.items()):
        c = color(cov, total)
        lines.append(f' "{a}" -> "{b}" [color="{c}", fontcolor="{c}", label="{cov}/{total}"];')
    lines.append("}")
    return "\n".join(lines)


def main():
    args = argparse.ArgumentParser(description="Diagrama de controle em Graphviz")
    args.add_argument("resultado", help="resultados/<projeto>.json")
    args.add_argument("--agrupar", nargs="*", default=[], help="pacotes que viram um nó só (ex.: fire.console)")
    args.add_argument("--formato", choices=["pdf", "png"], default="pdf")
    args = args.parse_args()

    path = Path(args.resultado)
    result = json.loads(path.read_text(encoding="utf-8"))
    dot_file = path.with_name(f"{path.stem}_controle.dot")
    dot_file.write_text(dot_source(result, args.agrupar), encoding="utf-8")
    out = dot_file.with_suffix(f".{args.formato}")
    extra = ["-Gdpi=200"] if args.formato == "png" else []
    subprocess.run(["dot", f"-T{args.formato}", *extra, str(dot_file), "-o", str(out)], check=True)
    print(f"Diagrama salvo em {out}")


if __name__ == "__main__":
    main()
