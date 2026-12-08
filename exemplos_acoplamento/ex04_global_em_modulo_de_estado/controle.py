# Componente: controle
# Ponto de entrada: ciclo(falha). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores, C2 controle -> velocidade
#   Dados (global estado.modo, todos os usos alcancaveis):
#     G1  sensores -> velocidade  D1 -> U1   (falha=True: D1 mata D0)
#     G2  estado   -> velocidade  D0 -> U1   (falha=False: D0 alcanca U1)
#   Dados (retorno): R1 e R2 de fator -> uso no print
#
# DECISOES:
#   - Todo arquivo .py e componente, inclusive estado.py (so dados).
#     A definicao pertence ao modulo da instrucao que escreveu o valor.
#   - O gabarito vem do ponto de entrada (qualquer valor de falha).
#     O main abaixo e a SUITE DE TESTES: so roda ciclo(True), entao deixa
#     G2 e R2 descobertos de proposito (caso para o nivel dinamico).
import sensores
import velocidade


def ciclo(falha):
    if falha:
        sensores.detectar_falha()     # C1
    print(velocidade.fator())         # C2, uso do retorno


if __name__ == "__main__":
    ciclo(True)
