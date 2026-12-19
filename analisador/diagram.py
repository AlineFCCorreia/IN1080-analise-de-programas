# Diagramas dos acoplamentos entre módulos, a partir de resultados/<projeto>.json.
# Controle: cada seta mostra cobertos/total e a cor indica a cobertura.
# Dados: cada seta vai da definição ao uso e mostra quantos pares há de cada tipo (P, R, G);
# se a cobertura de globais foi medida (case_study --cobertura globais ou completo), as setas G são coloridas por ela.
# Uso: python analisador/diagram.py resultados/<projeto>.json
import json
import sys
from collections import Counter
from pathlib import Path

from case_study import module_of

GREEN, YELLOW, RED, GRAY = "#2e7d32", "#f9a825", "#c62828", "#757575"
LETTER = {"parametro": "P", "retorno": "R", "global": "G"}


def node_id(module):
    """Mermaid não aceita ponto no nome do nó: fire.core -> fire_core."""
    return module.replace(".", "_")


def color(covered, total):
    """Verde: todas testadas; amarelo: parte; vermelho: nenhuma."""
    if covered == total:
        return GREEN
    if covered == 0:
        return RED
    return YELLOW


def edge_of(origin, target, modules):
    """(módulo de origem, módulo de destino), ou None se for o mesmo módulo ou desconhecido."""
    edge = (module_of(origin, modules), module_of(target, modules))
    if None in edge or edge[0] == edge[1]:
        return None
    return edge


def mermaid(edges, label, style, dashed=False):
    """edges: {(origem, destino): ...}. label e style recebem (aresta, valor) e devolvem texto."""
    used = sorted({m for edge in edges for m in edge[:2]})
    arrow = "-.->" if dashed else "-->"
    lines = ["```mermaid", "graph LR"]
    for m in used:
        lines.append(f'  {node_id(m)}["{m}"]')
    styles = []
    for i, (edge, value) in enumerate(sorted(edges.items())):
        origin, target = edge[:2]
        lines.append(f'  {node_id(origin)} {arrow}|"{label(edge, value)}"| {node_id(target)}')
        styles.append(f"  linkStyle {i} {style(edge, value)}")
    return "\n".join(lines + styles + ["```"]) + "\n"


def control_diagram(result, modules):
    covered_pairs = {tuple(p) for p in result["cobertos"]}
    total, covered = Counter(), Counter()
    for de, para in result["controle"]:
        edge = edge_of(de, para, modules)
        if edge is None:
            continue
        total[edge] += 1
        if (de, para) in covered_pairs:
            covered[edge] += 1
    return mermaid(total,
                   label=lambda e, n: f"{covered[e]}/{n}",
                   style=lambda e, n: f"stroke:{color(covered[e], n)},stroke-width:{min(1 + n, 6)}px")


def data_diagram(result, modules):
    """Uma seta cinza por par de módulos com P e R; se a cobertura de globais foi medida,
    uma seta à parte para G, colorida pela cobertura (como no controle)."""
    measured = result.get("globais_cobertos")              # None: globais não foram medidas
    covered_globals = {tuple(g) for g in measured or []}
    edges = {}                                             # (origem, destino, grupo) -> Counter
    for tipo, var, d, u in result["dados"]:
        edge = edge_of(d, u, modules)                      # da definição para o uso
        if edge is None:
            continue
        group = "G" if tipo == "global" and measured is not None else "PR"
        c = edges.setdefault((*edge, group), Counter())
        c[tipo] += 1
        if group == "G" and (var, d, u) in covered_globals:
            c["cobertos"] += 1

    def label(edge, c):
        if edge[2] == "G":
            return f"G {c['cobertos']}/{c['global']}"
        return " ".join(f"{LETTER[t]}{c[t]}" for t in LETTER if c[t])

    def style(edge, c):
        n = sum(c[t] for t in LETTER)
        stroke = color(c["cobertos"], c["global"]) if edge[2] == "G" else GRAY
        return f"stroke:{stroke},stroke-width:{min(1 + n, 6)}px"

    return mermaid(edges, label=label, style=style, dashed=True)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    path = Path(sys.argv[1])
    result = json.loads(path.read_text(encoding="utf-8"))
    modules = result["modulos"]

    for name, diagram in (("controle", control_diagram), ("dados", data_diagram)):
        out = path.with_name(f"{path.stem}_{name}.md")
        out.write_text(diagram(result, modules), encoding="utf-8")
        print(f"Diagrama de {name} salvo em {out}")


if __name__ == "__main__":
    main()