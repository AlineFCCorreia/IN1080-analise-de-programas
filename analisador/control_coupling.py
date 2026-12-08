# Analisador de acoplamento de controle
# Acha, em cada módulo de uma pasta, as chamadas a funções de OUTROS módulos
# do projeto. Cada chamada é um acoplamento de controle.
# Saída no formato do gabarito: controle.ciclo:L9 -> sensores.calibrar

import tree_sitter_python as tspython
from tree_sitter import Language, Parser
from pathlib import Path

PY = Language(tspython.language())
parser = Parser(PY)


def find_imports(node, imports):
    """Percorre a árvore e guarda em `imports` o nome de cada módulo importado.
    Ex.: `import sensores` -> imports ganha 'sensores'."""

    # Um `import sensores` vira um nó import_statement com dois filhos:
    #   import       (a palavra-chave, não interessa)
    #   dotted_name  (o nome do módulo, é o que queremos)
    if node.type == 'import_statement':  
        for child in node.children:
            if child.type == 'dotted_name':
                #print(child.type, child.text.decode())
                imports.add(child.text.decode())
    for child in node.children:
            find_imports(child, imports)

def find_calls(node, imports, path, function=None):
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
            if module in imports:                       # Só conta se o "algo" for um módulo importado do projeto.
                func = first.children[2].text.decode()  # Filhos do attribute: [0] o módulo, [1] o ponto, [2] a função
                origin = Path(path).stem                # Monta a origem: controle.ciclo (dentro de função) ou controle (fora)
                if function:
                    origin = f"{origin}.{function}"
                #print(f'L{line} {first.type} {first.text.decode()}')
                print(f"{origin}:L{line} -> {module}.{func}")
                
    for child in node.children:
        find_calls(child, imports, path, function)



def run_control_analysis(folder):
    """Roda a análise em todos os .py de uma pasta (um exemplo)."""
    # Nomes dos módulos que existem na pasta: {'controle', 'sensores', ...}
    # Serve para ignorar imports da biblioteca padrão (ex.: importlib no ex05).

    folder_modules = {f.stem for f in Path(folder).glob("*.py")}   
    for file in Path(folder).glob("*.py"):
        imports = set()                                  # recomeça vazio a cada arquivo (imports de um não valem no outro)
        code = open(file, "rb").read()
        root = parser.parse(code).root_node
        find_imports(root, imports)
        imports = imports & folder_modules
        find_calls(root, imports, file)
        # ver_funcoes(root)

# def ver_funcoes(node):
#     if node.type == 'function_definition':
#             print(node.child_by_field_name('name').text.decode())
#     for child in node.children:
#         ver_funcoes(child)

for pasta in sorted(Path("exemplos_acoplamento").glob("ex*")):
    print(f"=== {pasta.name} ===")
    run_control_analysis(pasta)
