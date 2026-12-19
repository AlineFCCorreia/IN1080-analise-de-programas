# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores.criar (funcao fabrica: DENTRO do escopo)
#             C2 controle -> sensores.Sensor.ler (metodo do objeto devolvido: FORA do escopo)
#     Por que fora: aqui nem a classe aparece no controle; o tipo de s so se sabe olhando o return de criar.
#   Dados: R1 retorno de criar (o objeto) -> U1 primeiro uso de s (DENTRO do escopo).
import sensores


def ciclo():
    s = sensores.criar()    # C1
    s.ler()                 # C2 (fora do escopo);  U1


if __name__ == "__main__":
    ciclo()
