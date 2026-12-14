# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> app.sensores (import app.sensores)
#             C2 app.sensores -> app.velocidade (import relativo: from . import velocidade;
#                o "." e o pacote atual, entao velocidade = app.velocidade)
#   Dados: nenhum (as funcoes nao recebem argumentos e o retorno nao e usado).
# Depende do ex14: import relativo so existe dentro de um pacote.
import app.sensores


def ciclo():
    app.sensores.calibrar()     # C1


if __name__ == "__main__":
    ciclo()
