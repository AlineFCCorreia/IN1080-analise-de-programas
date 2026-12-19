# Gera exemplos combinando FORMA DO IMPORT x LUGAR DA CHAMADA.
# Cada exemplo tem um unico acoplamento de controle (C1) e, quando o retorno
# da chamada e usado, um acoplamento de dados de retorno (R1).
# O gabarito sai do proprio gerador.
# Saida: exemplos_gerados/gNN_<import>__<lugar>/ (apaga e recria a pasta toda).
# Uso (desta pasta): python gerar_combinacoes.py

import json
import shutil
from pathlib import Path

AQUI = Path(__file__).parent
SAIDA = AQUI / "exemplos_gerados"

# forma do import: (nome curto, linha de import, expressao da chamada,
#                   arquivo de quem chama, arquivo chamado, destino no gabarito)
IMPORTS = [
    ("import",            "import sensores",                    "sensores.calibrar()",     "controle.py",     "sensores.py",     "sensores.calibrar"),
    ("import_as",         "import sensores as s",               "s.calibrar()",            "controle.py",     "sensores.py",     "sensores.calibrar"),
    ("from",              "from sensores import calibrar",      "calibrar()",              "controle.py",     "sensores.py",     "sensores.calibrar"),
    ("from_as",           "from sensores import calibrar as c", "c()",                     "controle.py",     "sensores.py",     "sensores.calibrar"),
    ("import_pacote",     "import app.sensores",                "app.sensores.calibrar()", "controle.py",     "app/sensores.py", "app.sensores.calibrar"),
    ("from_pacote_modulo","from app import sensores",           "sensores.calibrar()",     "controle.py",     "app/sensores.py", "app.sensores.calibrar"),
    ("relativo",          "from .sensores import calibrar",     "calibrar()",              "app/controle.py", "app/sensores.py", "app.sensores.calibrar"),
]

# lugar da chamada: (nome curto, corpo do arquivo, funcao de origem, usa o retorno?)
# {CALL} = a chamada. ciclo() existe sempre, para o exemplo poder ser executado.
# Se o retorno e usado (condicao do if, return/repasse, argumento de outra chamada),
# ha tambem um acoplamento de dados de retorno: return True do chamado -> linha da chamada.
LUGARES = [
    ("modulo",    "{CALL}                  # C1\n\n\ndef ciclo():\n    pass\n", None,    False),
    ("funcao",    "def ciclo():\n    {CALL}              # C1\n",               "ciclo", False),
    ("condicao",  "def ciclo():\n    if {CALL}:          # C1, U1\n        pass\n", "ciclo", True),
    ("retorno",   "def ciclo():\n    return {CALL}       # C1, U1 (repasse)\n", "ciclo", True),
    ("argumento", "def ciclo():\n    print({CALL})       # C1, U1\n",           "ciclo", True),
]

CHAMADO = "# Componente: {mod}\ndef calibrar():\n    return True                # R1 (definicao do retorno)\n"
LINHA_RETURN = 3   # linha do "return True" no arquivo chamado


def nome_modulo(arquivo):
    return arquivo.removesuffix(".py").replace("/", ".")


def gerar():
    if SAIDA.exists():
        shutil.rmtree(SAIDA)
    n = 0
    for imp, linha_import, call, quem, chamado, destino in IMPORTS:
        for lugar, corpo, funcao, usa_retorno in LUGARES:
            n += 1
            nome = f"g{n:02d}_{imp}__{lugar}"
            pasta = SAIDA / nome
            origem_mod = nome_modulo(quem)
            if usa_retorno:
                dados_txt = f"#   Dados: R1 retorno de {destino} -> U1 (linha da chamada)\n"
            else:
                dados_txt = "#   Dados: nenhum (o retorno e descartado)\n"
            cabecalho = (f"# Componente: {origem_mod}\n"
                         f"# GERADO por gerar_combinacoes.py: import = {imp}, lugar da chamada = {lugar}\n"
                         f"# ACOPLAMENTOS ESPERADOS\n"
                         f"#   Controle: C1 {origem_mod} -> {destino}\n"
                         + dados_txt +
                         f"{linha_import}\n\n\n")
            texto = cabecalho + corpo.replace("{CALL}", call)
            linha = next(i for i, l in enumerate(texto.splitlines(), 1) if "# C1" in l)
            origem = f"{origem_mod}.{funcao}" if funcao else origem_mod
            for arq, conteudo in [(quem, texto), (chamado, CHAMADO.format(mod=nome_modulo(chamado)))]:
                p = pasta / arq
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(conteudo, encoding="utf-8")
            dados = []
            if usa_retorno:
                dados.append({"id": "R1", "tipo": "retorno", "var": "calibrar",
                              "def": f"{destino}:L{LINHA_RETURN}", "uso": f"{origem}:L{linha}",
                              "coberto": True, "escopo": "dentro"})
            gabarito = {
                "exemplo": nome,
                "descricao": f"Gerado: import '{linha_import}' com a chamada no lugar '{lugar}'",
                "entrada": f"{origem_mod}.ciclo",
                "suite": ["ciclo()"],
                "controle": [{"id": "C1", "de": f"{origem}:L{linha}", "para": destino,
                              "coberto": True, "escopo": "dentro"}],
                "dados": dados,
            }
            (pasta / "gabarito.json").write_text(
                json.dumps(gabarito, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{n} exemplos gerados em {SAIDA}")


if __name__ == "__main__":
    gerar()
