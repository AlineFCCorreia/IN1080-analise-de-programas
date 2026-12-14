# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores.Sensor (criar o objeto chama o construtor: DENTRO do escopo)
#             C2 controle -> sensores.Sensor.ler (metodo chamado pelo objeto: FORA do escopo)
#     Por que fora: s e uma variavel, nao um modulo; saber que s e um Sensor exige analise de tipos.
#   Dados: nenhum anotado (o construtor nao tem return explicito).
import sensores


def ciclo():
    s = sensores.Sensor()   # C1
    s.ler()                 # C2 (fora do escopo)


if __name__ == "__main__":
    ciclo()
