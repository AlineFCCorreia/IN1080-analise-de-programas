# Componente: velocidade
def calcular(pressao_total, pressao_estatica):
    if pressao_total < pressao_estatica:               # U1: PRIMEIRO uso dos dois parametros
        return 0.0                                     # R1
    return (pressao_total - pressao_estatica) * 10     # U2: nao e primeiro uso (U1 vem antes); R2
