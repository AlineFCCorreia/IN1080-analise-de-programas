# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> app.sensores (funcao importada de um pacote: from app.sensores import calibrar)
#   Dados: nenhum (as funcoes nao recebem argumentos e o retorno nao e usado, pronto() nao e chamado).
from app.sensores import calibrar


def ciclo():
    calibrar()              # C1


if __name__ == "__main__":
    ciclo()
