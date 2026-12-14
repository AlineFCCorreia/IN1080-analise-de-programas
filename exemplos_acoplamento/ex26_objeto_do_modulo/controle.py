# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores.Sensor.ler (metodo de um objeto criado DENTRO de sensores: FORA do escopo)
#     Por que fora: radar e um objeto, nao uma funcao; saber que radar e um Sensor exige analise de tipos.
#   Dados: nenhum.
import sensores


def ciclo():
    sensores.radar.ler()    # C1 (fora do escopo)


if __name__ == "__main__":
    ciclo()
