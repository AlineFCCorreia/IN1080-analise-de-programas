# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores (chamada na CONDICAO do if)
#             C2 controle -> velocidade (chamada dentro do bloco do if)
#   Dados: nenhum (as funcoes nao recebem argumentos e o retorno nao e usado).
import sensores
import velocidade


def ciclo():
    if sensores.pronto():       # C1
        velocidade.calcular()   # C2


if __name__ == "__main__":
    ciclo()
