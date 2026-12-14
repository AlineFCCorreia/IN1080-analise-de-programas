# Componente: controle
# Ponto de entrada: o proprio modulo (import controle). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores (from import, chamada FORA de funcao: origem "controle")
#             C2 controle -> sensores (from import, chamada DENTRO de ciclo)
#   Dados: nenhum (as funcoes nao recebem argumentos e o retorno nao e usado).
from sensores import calibrar

calibrar()                  # C1 (nivel do modulo)


def ciclo():
    calibrar()              # C2


if __name__ == "__main__":
    ciclo()
