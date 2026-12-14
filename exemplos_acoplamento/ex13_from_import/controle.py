# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores (calibrar importada com from: chamada sem "sensores.")
#             C2 controle -> velocidade (import normal)
#   NAO ESPERADO: ajustar() e funcao do proprio controle (chamada interna).
#   Dados: nenhum (as funcoes nao recebem argumentos e o retorno nao e usado).
import velocidade
from sensores import calibrar


def ajustar():
    print("ajuste local")


def ciclo():
    calibrar()              # C1
    ajustar()               # chamada interna: nao conta
    velocidade.calcular()   # C2


if __name__ == "__main__":
    ciclo()
