# Componente: controle
# Ponto de entrada: ciclo(falha). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> velocidade.reduzir (NAO coberto: a suite so usa falha=False)
#             C2 controle -> sensores.ler (coberto)
#     Os dois pares estao na MESMA linha: a cobertura de linha nao os separa.
#   Dados: nenhum (o valor da expressao e descartado).
# SUITE: ciclo(False)
import sensores
import velocidade


def ciclo(falha):
    velocidade.reduzir() if falha else sensores.ler()    # C1 (nao coberto), C2


if __name__ == "__main__":
    ciclo(False)
