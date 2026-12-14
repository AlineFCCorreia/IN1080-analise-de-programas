# Componente: controle
# Ponto de entrada: ciclo(modo). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores.ler, no ramo "inicio" (coberto)
#             C2 controle -> sensores.ler, no outro ramo (NAO coberto)
#     A FUNCAO ler foi chamada, mas so por um dos dois call sites: a cobertura e por PAR.
#   Dados: nenhum (o retorno de ler e descartado).
# SUITE: ciclo("inicio")
import sensores


def ciclo(modo):
    if modo == "inicio":
        sensores.ler()          # C1
    else:
        sensores.ler()          # C2 (nao coberto)


if __name__ == "__main__":
    ciclo("inicio")
