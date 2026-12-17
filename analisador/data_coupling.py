# Analisador de acoplamento de dados (so parâmetros por enquanto)
from pathlib import Path
from control_coupling import parser, module_name, run_control_analysis


def find_functions(node, module, functions):
    """Guarda cada função do arquivo: functions['velocidade.calcular'] = nó function_definition."""
    if node.type == "function_definition":
        name = node.child_by_field_name("name").text.decode()
        functions[f"{module}.{name}"] = node
    for child in node.children:
        find_functions(child, module, functions)


def parameter_names(function):
    """Nomes dos parâmetros: def calcular(pressao_total, pressao_estatica) -> ['pressao_total', 'pressao_estatica']."""
    names = []
    for p in function.child_by_field_name("parameters").children:
        if p.type == "identifier":
            names.append(p.text.decode())
    return names


def find_uses(node, name, lines):
    """Guarda em `lines` todas as linhas em que `name` aparece."""
    if node.type == "identifier" and node.text.decode() == name:
        lines.append(node.start_point[0] + 1)
    for child in node.children:
        find_uses(child, name, lines)



def run_data_analysis(folder):
    functions = {}
    for file in Path(folder).rglob("*.py"):
        if file.name.startswith("test_"):
            continue
        root = parser.parse(open(file, "rb").read()).root_node
        find_functions(root, module_name(file, folder), functions)

    pairs = []
    for de, para in run_control_analysis(folder):
        if para not in functions:
            continue
        function = functions[para]
        body = function.child_by_field_name("body")          # só o corpo, não a linha do def
        for name in parameter_names(function):
            lines = []
            find_uses(body, name, lines)
            if lines:
                pairs.append(("parametro", name, de, f"{para}:L{lines[0]}"))
    return pairs


if __name__ == "__main__":
    for pasta in sorted(Path("exemplos_acoplamento").glob("ex*")):
        print(f"=== {pasta.name} ===")
        for tipo, var, d, u in run_data_analysis(pasta):
            print(f"{tipo:9} {var:18} {d} -> {u}")