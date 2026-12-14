# Analisador de acoplamento de controle
# Acha, em cada módulo de uma pasta, as chamadas a funções de OUTROS módulos
# do projeto. Cada chamada é um acoplamento de controle.
# Saída no formato do gabarito: controle.ciclo:L9 -> sensores.calibrar

import tree_sitter_python as tspython
from tree_sitter import Language, Parser
from pathlib import Path

PY = Language(tspython.language())
parser = Parser(PY)


def module_name(file, folder):
    rel = Path(file).relative_to(folder) 
    no_py = rel.with_suffix("")
    name =  ".".join(no_py.parts)
    # print(name)
    return name

def package_of(module):
    """Pacote de um módulo: 'app.sensores' -> 'app'; 'controle' -> ''."""
    if "." in module:
        return module.rsplit(".", 1)[0]
    return ""


def find_imports(node, imports, from_imports, current_module, folder_modules):
    """Percorre a árvore e guarda em `imports` cada módulo importado,
    no formato {nome usado no código: nome real do módulo}.
    Ex.: `import sensores`      -> {'sensores': 'sensores'}
         `import sensores as s` -> {'s': 'sensores'}"""

    # Filhos de um import_statement:
    #   import          (a palavra-chave)
    #   dotted_name     import sensores       -> o próprio nome do módulo
    #   aliased_import  import sensores as s  -> campos 'name' (sensores) e 'alias' (s)
    if node.type == 'import_statement':  
        for child in node.children:
            if child.type == 'aliased_import':
                module = child.child_by_field_name('name').text.decode()
                alias = child.child_by_field_name('alias').text.decode()
                #print(module, alias)
                imports[alias] = module
            elif child.type == 'dotted_name':
                module = child.text.decode()
                imports[module] = module   
    elif node.type == 'import_from_statement':
        origin = node.child_by_field_name('module_name')
        if origin.type == 'relative_import':                  # from . import velocidade
            package = package_of(current_module)
            for item in node.children_by_field_name('name'):
                imported = item.text.decode()
                if package:
                    imports[imported] = f"{package}.{imported}"
                else:
                    imports[imported] = imported
        else:                                                 # from sensores import calibrar
            module = origin.text.decode()
            for item in node.children_by_field_name('name'):
                if item.type == 'aliased_import':
                    func = item.child_by_field_name('name').text.decode()
                    alias = item.child_by_field_name('alias').text.decode()
                    from_imports[alias] = (module, func)
                elif item.type == 'dotted_name':
                    name = item.text.decode()
                    full = f"{module}.{name}"            # 'app.sensores'
                    if full in folder_modules:
                        imports[name] = full
                    else:
                        from_imports[name] = (module, name)  #name = func
    for child in node.children:
        find_imports(child, imports, from_imports, current_module, folder_modules)

def find_calls(node, imports, from_imports, path, folder, function=None):
    """Percorre a árvore e imprime cada chamada a outro módulo do projeto.
    `function` guarda o nome da função em que estamos (None = fora de qualquer função)."""

    # Ao entrar em um `def`, guarda o nome da função.
    # Filhos de function_definition: def, identifier (o nome), parameters, :, block
    # child_by_field_name('name') pega o nome pelo campo, sem depender da posição.
    if node.type == 'function_definition':
        function = node.child_by_field_name('name').text.decode()
    if node.type ==  'call':                            # Toda chamada de função vira um nó `call`
        line = node.start_point[0]+1                    # start_point conta a linha a partir de 0; +1 = linha do editor
        first = node.children[0]                        # primeiro filho do call: o que está sendo chamado
        if first.type == 'attribute':                   # Se o primeiro filho é `attribute`, a chamada tem o formato algo.funcao()
            module= first.children[0].text.decode()     # (Se fosse `identifier`, como ciclo(), seria função do mesmo arquivo: não conta.)
            if module in imports:                       # Só conta se o "algo" ou o apelido de um for um módulo importado do projeto.
                func = first.children[2].text.decode()  # Filhos do attribute: [0] o módulo, [1] o ponto, [2] a função
                origin = module_name(path, folder)                # Monta a origem: controle.ciclo (dentro de função) ou controle (fora)
                if function:
                    origin = f"{origin}.{function}"
                #print(f'L{line} {first.type} {first.text.decode()}')
                print(f"{origin}:L{line} -> {imports[module]}.{func}")
        elif first.type == 'identifier':
            name = first.text.decode()
            if name in from_imports:
                module, func = from_imports[name]
                origin =  module_name(path, folder) 
                if function:
                    origin = f"{origin}.{function}"
                print(f"{origin}:L{line} -> {module}.{func}")
                
                 
             
                
    for child in node.children:
        find_calls(child, imports, from_imports, path, folder, function)


def run_control_analysis(folder):
    """Roda a análise em todos os .py de uma pasta (um exemplo)."""
    # Nomes dos módulos que existem na pasta: {'controle', 'sensores', ...}
    # Serve para ignorar imports da biblioteca padrão (ex.: importlib no ex05).

    folder_modules = {module_name(f, folder) for f in Path(folder).rglob("*.py")}
    for file in Path(folder).rglob("*.py"):
        imports = {} 
        from_imports = {}                                 # recomeça vazio a cada arquivo (imports de um não valem no outro)
        code = open(file, "rb").read()
        root = parser.parse(code).root_node
        current = module_name(file, folder)
        find_imports(root, imports, from_imports, current, folder_modules)
        imports = {alias: module for alias, module in imports.items() if module in folder_modules}
        from_imports = {alias: (mod, func) for alias, (mod, func) in from_imports.items() if mod in folder_modules}
        find_calls(root, imports, from_imports, file, folder)


for pasta in sorted(Path("exemplos_acoplamento").glob("ex*")):
    print(f"=== {pasta.name} ===")
    run_control_analysis(pasta)




