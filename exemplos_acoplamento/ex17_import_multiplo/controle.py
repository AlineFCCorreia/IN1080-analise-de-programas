# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores
#             C2 controle -> velocidade
#     (os dois modulos importados na MESMA linha: import sensores, velocidade)
#   Dados: nenhum (as funcoes nao recebem argumentos e o retorno nao e usado, pronto() nao e chamado).
import sensores, velocidade


def ciclo():
    sensores.calibrar()     # C1
    velocidade.calcular()   # C2


if __name__ == "__main__":
    ciclo()
