# Componente: sensores
import velocidade


def processar(valor, voltas):                     # def de P4, P5 e de R1, R3 (o return valor devolve o parametro)
    if voltas == 0:                               # uso de P3, P10
        return valor                              # uso de P1, P8 (ramo voltas == 0)
    return velocidade.calcular(valor, voltas)     # C2; uso de P2, P9 (outro ramo); def de R2, R4; uso de R5
