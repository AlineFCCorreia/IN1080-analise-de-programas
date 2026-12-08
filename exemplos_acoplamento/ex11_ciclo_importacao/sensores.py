# Componente: sensores
import velocidade


def processar(valor, voltas):
    if voltas == 0:
        return valor
    return velocidade.calcular(valor, voltas)   # C2
