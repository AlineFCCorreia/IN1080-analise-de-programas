# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores, C2 controle -> velocidade
#   Dados (global):
#     G1  controle -> velocidade  D2 -> U1   (D2 e a ultima escrita antes do uso)
#   Dados (retorno): R2 de fator -> uso no print
#   NAO ESPERADO:
#     sensores -> velocidade  D1 -> U1, porque D2 sobrescreve D1 antes do uso.
#     estado -> velocidade    D0 -> U1, pelo mesmo motivo.
#     R1 -> print: no uso, modo e sempre "NORMAL", entao R1 nunca executa.
#     Uma analise que nao acompanha valores reporta R1 (falso positivo esperado).
#
# Este caso separa uma analise ingenua (todo def x todo uso) de uma que usa
# reaching definitions: a ingenua reporta D1 -> U1, que e um falso positivo.
import estado
import sensores
import velocidade


def ciclo():
    sensores.detectar_falha()     # C1  (escreve D1 em estado.modo)
    estado.modo = "NORMAL"        # D2  (sobrescreve)
    print(velocidade.fator())     # C2  (le U1), uso do retorno


if __name__ == "__main__":
    ciclo()
