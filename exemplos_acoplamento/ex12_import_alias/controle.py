# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores (chamada pelo apelido s)
#             C2 controle -> velocidade (import normal)
#   Dados: nenhum (as funções não recebem argumentos e o retorno não é usado).
import sensores as s
import velocidade


def ciclo():
    s.calibrar()            # C1
    velocidade.calcular()   # C2


if __name__ == "__main__":
    ciclo()
