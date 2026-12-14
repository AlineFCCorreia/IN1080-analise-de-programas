# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> app.sensores (pacote em subpasta: import app.sensores)
#             C2 app.sensores -> app.velocidade (import absoluto: import app.velocidade)
#   Dados: nenhum (as funcoes nao recebem argumentos e o retorno nao e usado).
import app.sensores


def ciclo():
    app.sensores.calibrar()     # C1


if __name__ == "__main__":
    ciclo()
