# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores.Sensor (classe importada com from: DENTRO do escopo)
#             C2 controle -> sensores.Sensor.ler (metodo chamado pelo objeto: FORA do escopo)
#   Dados: O1 retorno do construtor (fora do escopo): objeto de sensores usado em s.ler() (L12).
from sensores import Sensor


def ciclo():
    s = Sensor()            # C1
    s.ler()                 # C2 (fora do escopo); uso de O1


if __name__ == "__main__":
    ciclo()
