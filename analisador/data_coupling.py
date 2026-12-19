# Analisador de acoplamento de dados (so parâmetros por enquanto)
from pathlib import Path
from control_coupling import parser, module_name, run_control_analysis, find_imports
from utils import is_test_file
import sys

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


def find_call(node, line, names, calls):
    """Guarda em `calls` os nós call que estão na linha `line` e chamam `func_name`."""
    if node.type == "call" and node.start_point[0] + 1 == line:
        called = node.child_by_field_name("function").text.decode()
        if called.split(".")[-1] in names:
            calls.append(node)   
    for child in node.children:
        find_call(child, line, names, calls)


def find_assignments(node, name, lines):
    """Guarda as linhas de cada `name = ...`."""
    if node.type == "assignment":
        left = node.child_by_field_name("left")
        if left.type == "identifier" and left.text.decode() == name:
            lines.append(node.start_point[0] + 1)
    for child in node.children:
        find_assignments(child, name, lines)


def last_def(function, name, before):
    """Última linha antes de `before` em que `name` recebe valor na função:
    o próprio def (se for parâmetro) ou uma atribuição name = ...  (None se não achar)."""
    lines = []
    if name in parameter_names(function):
        lines.append(function.start_point[0] + 1)               # a linha do def
    find_assignments(function.child_by_field_name("body"), name, lines)
    lines = [l for l in lines if l < before]
    if lines:
        return max(lines)
    return None


def find_returns(node, returns):
    """Guarda o nó de cada `return <valor>`."""
    if node.type == "return_statement" and len(node.children) > 1:
        returns.append(node)
    for child in node.children:
        find_returns(child, returns)


def return_use(call, caller, call_line):
    """Onde o resultado da chamada é usado em quem chama (None = não é usado)."""
    node = call
    parent = call.parent

    # sobe pelos nós que só REPASSAM o valor: parênteses e os ramos de um ternário
    while (parent.type == "parenthesized_expression"
           or (parent.type == "conditional_expression" and parent.named_children[1] != node)):
        node = parent
        parent = parent.parent

    # c) a chamada está sozinha na linha: o resultado é jogado fora
    if parent.type == "expression_statement":
        return None

    # a) guardado numa variável: v = f()  ->  primeiro uso de v DEPOIS da chamada
    if parent.type == "assignment" and parent.child_by_field_name("right") == node:
        var = parent.child_by_field_name("left").text.decode()
        lines = []
        find_uses(caller.child_by_field_name("body"), var, lines)
        after = [l for l in lines if l > call_line]
        if after:
            return after[0]
        return None

    # b) usado direto: print(f()), if f():, return f()  ->  a própria linha da chamada
    return call_line


def find_global_statements(node, names):
    """Guarda em `names` os nomes declarados com `global` (global a, b -> {'a', 'b'})."""
    if node.type == "global_statement":
        for child in node.children:
            if child.type == "identifier":
                names.add(child.text.decode())
    for child in node.children:
        find_global_statements(child, names)


def find_globals(node, module, imports, writes, reads, scope=None, declared=set()):
    # ao entrar numa função ou classe, muda o local
    if node.type == "function_definition":
        scope = node.child_by_field_name("name").text.decode()
        declared = set()
        find_global_statements(node.child_by_field_name("body"), declared)
    elif node.type == "class_definition":            # corpo de classe NÃO é nível do módulo
        scope = node.child_by_field_name("name").text.decode()
        declared = set()

    if scope:
        where = f"{module}.{scope}:L{node.start_point[0] + 1}"
    else:
        where = f"{module}:L{node.start_point[0] + 1}"

    # ESCRITAS
    if node.type == "assignment":
        left = node.child_by_field_name("left")
        if left.type == "attribute":                         # forma 1: estado.modo = 
            obj = left.child_by_field_name("object").text.decode()
            if obj in imports:
                attr = left.child_by_field_name("attribute").text.decode()
                writes.append((f"{imports[obj]}.{attr}", module, where))
        elif left.type == "identifier":                      # formas 2 e 3: pressao_estatica = 
            name = left.text.decode()
            if scope is None or name in declared:              # nível do módulo, ou declarada com global
                writes.append((f"{module}.{name}", module, where))

    # LEITURAS: um modulo.var que não é escrita nem chamada
    if node.type == "attribute":
        parent = node.parent
        is_write = parent.type == "assignment" and parent.child_by_field_name("left") == node
        is_call = parent.type == "call" and parent.child_by_field_name("function") == node
        obj = node.child_by_field_name("object").text.decode()
        if obj in imports and not is_write and not is_call:
            attr = node.child_by_field_name("attribute").text.decode()
            reads.append((f"{imports[obj]}.{attr}", module, where))

    for child in node.children:
        find_globals(child, module, imports, writes, reads, scope, declared)        


def run_data_analysis(folder):
    # --- 1. lê os arquivos: guarda as funções e os apelidos de cada módulo ---
    functions = {}
    aliases = {}        
    writes = []
    reads = []                                            
    folder_modules = {module_name(f, folder) for f in Path(folder).rglob("*.py")}   
    for file in Path(folder).rglob("*.py"):
        if is_test_file(file):
            continue
        root = parser.parse(open(file, "rb").read()).root_node
        module = module_name(file, folder)                         
        find_functions(root, module, functions)
        imports, from_imports = {}, {}                              
        find_imports(root, imports, from_imports, module, folder_modules)   
        aliases[module] = from_imports
        imports = {alias: m for alias, m in imports.items() if m in folder_modules}
        find_globals(root, module, imports, writes, reads)                              

    # --- 2. para cada chamada do controle, monta os pares de parâmetro ---
    pairs = []
    for de, para in run_control_analysis(folder):
        if para not in functions:
            continue
        callee = functions[para]
        body = callee.child_by_field_name("body")
        short = para.split(".")[-1]                  # "ler_modo"

        #  acha a chamada na função de origem
        origin, call_line = de.rsplit(":L", 1)          # "controle.ciclo", "16"
        call_line = int(call_line)
        caller = functions.get(origin)                   # None se a chamada estiver fora de função
        args = []
        call = None
        if caller is not None:
           
            caller_module = origin.rsplit(".", 1)[0]     # "controle"
            names = {short}
            for used, (mod, func) in aliases.get(caller_module, {}).items():
                if func == short:
                    names.add(used)                      # apelido, ex.: "lm"
            calls = []
            find_call(caller, call_line, names, calls)
            if calls:
                call = calls[0]
                for a in call.child_by_field_name("arguments").children:
                    if a.type not in ("(", ")", ","):
                        args.append(a)

        for i, name in enumerate(parameter_names(callee)):
            lines = []
            find_uses(body, name, lines)
            if not lines:
                continue
            definition = de                               # padrão: a linha da chamada
            #  se o argumento for uma variável, procura a última definição dela
            if i < len(args) and args[i].type == "identifier":
                line = last_def(caller, args[i].text.decode(), call_line)
                if line is not None:
                    definition = f"{origin}:L{line}"
            pairs.append(("parametro", name, definition, f"{para}:L{lines[0]}"))
                # retorno: cada return do chamado -> onde o resultado é usado em quem chama ---
        if call is not None:
            use = return_use(call, caller, call_line)
            if use is not None:
                returns = []
                find_returns(body, returns)
                for ret in returns:
                    r = ret.start_point[0] + 1                      # a linha do return
                    value = ret.children[1]                          # o que vem depois do "return"
                    if value.type == "identifier":                   # return y: procura onde y recebeu valor
                        line = last_def(callee, value.text.decode(), r)
                        if line is not None:
                            r = line
                    pairs.append(("retorno", short, f"{para}:L{r}", f"{origin}:L{use}"))

    # global: toda escrita x toda leitura da mesma variável, em módulos diferentes
    for var_w, mod_w, d in writes:
        for var_r, mod_r, u in reads:
            if var_w == var_r and mod_w != mod_r:
                pairs.append(("global", var_w, d, u))

    return pairs


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) == 2:
        pastas = [Path(sys.argv[1])]
    else:
        pastas = sorted(Path("exemplos_acoplamento").glob("ex*"))
    for pasta in pastas:
        print(f"=== {pasta.name} ===")
        for tipo, var, d, u in run_data_analysis(pasta):
            print(f"{tipo:9} {var:18} {d} -> {u}")
            