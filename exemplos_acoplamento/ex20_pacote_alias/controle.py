# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> app.sensores (pacote com apelido: import app.sensores as s)
#   Dados: nenhum (as funcoes nao recebem argumentos e o retorno nao e usado, pronto() nao e chamado).
import app.sensores as s


def ciclo():
    s.calibrar()            # C1


if __name__ == "__main__":
    ciclo()
