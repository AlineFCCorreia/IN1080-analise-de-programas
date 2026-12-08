# Componente: controle
# ACOPLAMENTOS ESPERADOS (definicoes de Jin & Offutt, 1998)
#   Controle: C1 controle -> sensores, C2 controle -> velocidade
#   Dados (shared data), varias definicoes e um uso (caso da Rapita):
#     G1  sensores -> velocidade  D1 -> U1
#     G2  sensores -> velocidade  D2 -> U1
#   Dados (parametro): p1 e p2 -> primeiro uso em ler_sensores;
#                      200.0 -> primeiro uso de pressao_total em calcular
#   Dados (retorno): return de calcular -> uso no print
#   NAO ESPERADO: D0 -> U1. O valor inicial nunca alcanca U1 por um caminho
#   livre de definicao, porque ler_sensores sempre redefine a variavel antes.
#   (Uma analise que ignora a ordem das chamadas reportaria este par: falso
#   positivo conhecido.)
import sensores
import velocidade


def ciclo(p1, p2):
    sensores.ler_sensores(p1, p2)       # C1
    print(velocidade.calcular(200.0))   # C2


if __name__ == "__main__":
    import importlib
    for p1, p2 in [(100.0, 101.3), (100.0, 0)]:
        importlib.reload(sensores)    # cada teste parte do estado inicial
        ciclo(p1, p2)
