# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> app.radar (import app.radar)
#             C2 app.radar -> app.sensores (import relativo com nome: from .sensores import calibrar)
#   Dados: nenhum (as funcoes nao recebem argumentos e o retorno nao e usado, pronto() nao e chamado).
import app.radar


def ciclo():
    app.radar.medir()       # C1


if __name__ == "__main__":
    ciclo()
