# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# Baseado no ex08 (transitivo), com um modulo a mais (filtro) que fecha um
# CICLO DE IMPORTACAO: sensores -> velocidade -> filtro -> sensores.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores, C2 sensores -> velocidade,
#             C3 velocidade -> filtro, C4 filtro -> sensores
#   Dados: nao anotados. O ciclo de chamadas e recursao entre modulos, que
#   esta fora do escopo dos acoplamentos de dados.
# O contador `voltas` garante que a execucao termina (sem ele, o ciclo de
# chamadas seria infinito). A analise estatica nao executa o codigo, entao o
# ciclo nao a afeta: cada arquivo e lido separadamente.
import sensores


def ciclo():
    print(sensores.processar(101.3, 2))   # C1


if __name__ == "__main__":
    ciclo()
