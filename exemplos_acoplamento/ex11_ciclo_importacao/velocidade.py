# Componente: velocidade
import filtro


def calcular(pressao, voltas):                    # def de P7 (voltas repassado)
    return filtro.suavizar(pressao * 10, voltas)  # C3; uso de P4, P5, R6; def de P6, R5
