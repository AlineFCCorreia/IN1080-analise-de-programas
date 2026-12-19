# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# Baseado no ex08 (transitivo), com um modulo a mais (filtro) que fecha um
# CICLO DE IMPORTACAO: sensores -> velocidade -> filtro -> sensores.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores, C2 sensores -> velocidade,
#             C3 velocidade -> filtro, C4 filtro -> sensores
#   Dados: 10 pares de parametro (P1-P10) e 6 de retorno (R1-R6), no gabarito.json.
#   valor tem dois primeiros usos em processar: L7 e L8, um em cada ramo do if.
# O contador `voltas` garante que a execucao termina (sem ele, o ciclo de
# chamadas seria infinito). A analise estatica nao executa o codigo, entao o
# ciclo nao a afeta: cada arquivo e lido separadamente.
import sensores


def ciclo():
    print(sensores.processar(101.3, 2))   # C1; def de P1, P2, P3; uso de R1, R2


if __name__ == "__main__":
    ciclo()
