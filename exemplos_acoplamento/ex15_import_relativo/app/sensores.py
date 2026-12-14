# Componente: app.sensores
from . import velocidade


def calibrar():
    print("sensores calibrados")
    velocidade.calcular()       # C2 (import relativo)
