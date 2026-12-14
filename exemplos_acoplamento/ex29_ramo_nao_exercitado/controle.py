# Componente: controle
# Ponto de entrada: ciclo(falha). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores.ler (coberto)
#             C2 controle -> velocidade.reduzir (NAO coberto: a suite nunca usa falha=True)
#   Dados: nenhum (o retorno de ler e descartado).
# SUITE: ciclo(False)
import sensores
import velocidade


def ciclo(falha):
    sensores.ler()              # C1
    if falha:
        velocidade.reduzir()    # C2 (nao coberto)


if __name__ == "__main__":
    ciclo(False)
