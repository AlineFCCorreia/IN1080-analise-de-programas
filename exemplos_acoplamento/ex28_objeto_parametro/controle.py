# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores.Sensor (cria o objeto: DENTRO do escopo)
#             C2 controle -> velocidade.processar (passa o objeto: DENTRO do escopo)
#             C3 velocidade -> sensores.Sensor.ler (metodo do objeto RECEBIDO: FORA do escopo)
#     Por que fora: o tipo de sensor depende de quem chama processar (analise de apontadores).
#   Dados: P1 parametro s -> processar (DENTRO); O1 retorno do construtor -> L15 (FORA).
import sensores
import velocidade


def ciclo():
    s = sensores.Sensor()       # C1, definicao de s
    velocidade.processar(s)     # C2, P1; uso de O1


if __name__ == "__main__":
    ciclo()
