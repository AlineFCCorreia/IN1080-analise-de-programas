# Componente: velocidade
import sensores


def calcular(pressao_total):
    return (pressao_total - sensores.pressao_estatica) * 10   # U1
