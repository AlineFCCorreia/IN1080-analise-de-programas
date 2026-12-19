# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> app.sensores (MODULO importado com from: from app import sensores)
#   Dados: nenhum (as funcoes nao recebem argumentos e o retorno nao e usado, pronto() nao e chamado).
from app import sensores


def ciclo():
    sensores.calibrar()     # C1


if __name__ == "__main__":
    ciclo()
