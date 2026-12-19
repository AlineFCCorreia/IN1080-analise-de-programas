# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores (chamada na CONDICAO do if)
#             C2 controle -> velocidade (chamada dentro do bloco do if)
#   Dados (retorno, last-def-before-return -> first-use-after-call):
#   Dados: R1 retorno de sensores.pronto (L7) -> U1 uso na condicao do if (L12)   R1 -> U1   sensores -> controle 
import sensores
import velocidade

def ciclo():
    if sensores.pronto():       # C1, U1 (uso do retorno na condicao)
        velocidade.calcular()   # C2


if __name__ == "__main__":
    ciclo()
