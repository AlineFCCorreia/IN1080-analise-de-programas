# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores.Sensor.ler (metodo de um objeto criado DENTRO de sensores: FORA do escopo)
#     Por que fora: radar e um objeto, nao uma funcao; saber que radar e um Sensor exige analise de tipos.
#   Dados: G1 global sensores.radar (definida em sensores, L10) lida em controle (L11).
import sensores


def ciclo():
    sensores.radar.ler()    # C1 (fora do escopo); uso de G1


if __name__ == "__main__":
    ciclo()
