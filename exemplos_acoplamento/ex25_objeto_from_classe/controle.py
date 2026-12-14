# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores.Sensor (classe importada com from: DENTRO do escopo)
#             C2 controle -> sensores.Sensor.ler (metodo chamado pelo objeto: FORA do escopo)
#   Dados: nenhum anotado (o construtor nao tem return explicito).
from sensores import Sensor


def ciclo():
    s = Sensor()            # C1
    s.ler()                 # C2 (fora do escopo)


if __name__ == "__main__":
    ciclo()
