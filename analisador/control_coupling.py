# Analisador de acoplamento de controle
# Acha, em cada módulo de uma pasta, as chamadas a funções de OUTROS módulos
# do projeto. Cada chamada é um acoplamento de controle.
# Saída no formato do gabarito: controle.ciclo:L9 -> sensores.calibrar

import tree_sitter_python as tspython
from tree_sitter import Language, Parser
from pathlib import Path
from utils import is_test_file
import sys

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
    """Percorre a árvore e guarda os imports do arquivo em dois dicionários.

    imports:      {nome usado no código: nome real do MÓDULO}
                usado em chamadas com ponto, como sensores.calibrar()
    from_imports: {nome usado no código: (módulo, FUNÇÃO)}
                usado em chamadas sem ponto, como calibrar()

    Exemplos (arquivo app/radar.py, current_module = 'app.radar'):
        import sensores                  -> imports['sensores'] = 'sensores'
        import sensores as s             -> imports['s'] = 'sensores'
        import app.sensores              -> imports['app.sensores'] = 'app.sensores'
        from sensores import calibrar    -> from_imports['calibrar'] = ('sensores', 'calibrar')
        from app import sensores         -> imports['sensores'] = 'app.sensores'   (é módulo)
        from . import velocidade         -> imports['velocidade'] = 'app.velocidade'
        from .sensores import calibrar   -> from_imports['calibrar'] = ('app.sensores', 'calibrar')

    current_module: o módulo do arquivo que está sendo lido (para resolver o "." do import relativo).
    folder_modules: os módulos que existem na pasta (para saber se um nome do from é módulo ou função).
    """

    # import_statement (import m / import m as x). 
    # Filhos:
    #   dotted_name     import sensores       -> o proprio nome do modulo
    #   aliased_import  import sensores as s  -> campos 'name' (sensores) e 'alias' (s)
    #
    # import_from_statement (from m import x). Campos:
    #   module_name  de onde vem: dotted_name (sensores) ou relative_import (. / .sensores)
    #   name         o que foi importado: dotted_name (x) ou aliased_import (x as y)
    if node.type == 'import_statement':  
        for child in node.children:
            if child.type == 'aliased_import':
                module = child.child_by_field_name('name').text.decode()
                alias = child.child_by_field_name('alias').text.decode()
                imports[alias] = module
            elif child.type == 'dotted_name':
                module = child.text.decode()
                imports[module] = module   
    elif node.type == 'import_from_statement':
        origin = node.child_by_field_name('module_name')
        # modulo de origem (o que vem depois do "from")
        if origin.type == 'relative_import':                  # from . import velocidade / from .sensores import calibrar   
            module = package_of(current_module)
            for child in origin.children:
                if child.type == 'dotted_name':
                    sub = child.text.decode()   #sensores
                    if module:
                        module = f"{module}.{sub}"            # 'app.sensores'
                    else:
                        module = sub
        else:                                                 # from sensores import calibrar
            module = origin.text.decode()
        #    para cada nome importado, decidir se eh modulo ou funcao
        #   used = o nome que aparece no codigo (o alias, se houver)
        #   se modulo.nome eh um arquivo da pasta -> eh modulo  -> imports
        #   senao                                -> eh funcaoo  -> from_imports
        for item in node.children_by_field_name('name'):
            if item.type == 'aliased_import':
                name = item.child_by_field_name('name').text.decode()
                used = item.child_by_field_name('alias').text.decode()
            else:
                name = item.text.decode()
                used = name
            if module:
                full = f"{module}.{name}"            # 'app.sensores'
            else:
                full = name
            if full in folder_modules:
                imports[used] = full
            else:
                from_imports[used] = (module, name)  #name = func
    for child in node.children:
        find_imports(child, imports, from_imports, current_module, folder_modules)

def find_calls(node, imports, from_imports, path, folder, pairs, function=None):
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
                # print(f"{origin}:L{line} -> {imports[module]}.{func}")
                pairs.append((f"{origin}:L{line}", f"{imports[module]}.{func}"))
        elif first.type == 'identifier':
            name = first.text.decode()
            if name in from_imports:
                module, func = from_imports[name]
                origin =  module_name(path, folder) 
                if function:
                    origin = f"{origin}.{function}"
                # print(f"{origin}:L{line} -> {module}.{func}")
                pairs.append((f"{origin}:L{line}", f"{module}.{func}"))
                
                 
             
                
    for child in node.children:
        find_calls(child, imports, from_imports, path, folder, pairs, function)


def run_control_analysis(folder):
    """Roda a análise em todos os .py de uma pasta (um exemplo)."""
    # Nomes dos módulos que existem na pasta: {'controle', 'sensores', ...}
    # Serve para ignorar imports da biblioteca padrão (ex.: importlib no ex05).

    pairs = []
    folder_modules = {module_name(f, folder) for f in Path(folder).rglob("*.py")}
    for file in Path(folder).rglob("*.py"):
        if is_test_file(file):
            continue
        imports = {} 
        from_imports = {}                                 # recomeça vazio a cada arquivo (imports de um não valem no outro)
        code = open(file, "rb").read()
        root = parser.parse(code).root_node
        current = module_name(file, folder)
        find_imports(root, imports, from_imports, current, folder_modules)
        imports = {alias: module for alias, module in imports.items() if module in folder_modules}
        from_imports = {alias: (mod, func) for alias, (mod, func) in from_imports.items() if mod in folder_modules}
        find_calls(root, imports, from_imports, file, folder, pairs)
    return pairs

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) == 2:                                   # uma pasta: um exemplo ou um projeto
        pastas = [Path(sys.argv[1])]
    else:                                                    # nada indicado: todos os exemplos
        pastas = sorted(Path("exemplos_acoplamento").glob("ex*"))
    for pasta in pastas:
        print(f"=== {pasta.name} ===")
        for de, para in run_control_analysis(pasta):
            print(f"{de} -> {para}")




