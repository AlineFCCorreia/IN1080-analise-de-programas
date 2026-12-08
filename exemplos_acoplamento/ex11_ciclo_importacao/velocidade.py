# Componente: velocidade
import filtro


def calcular(pressao, voltas):
    return filtro.suavizar(pressao * 10, voltas)   # C3
