# Componente: app.sensores
import app.velocidade


def calibrar():
    print("sensores calibrados")
    app.velocidade.calcular()       # C2 (import absoluto)
