# Componente: sensores (dono da variavel global)
pressao_estatica = 0.0          # D0 (valor inicial)


def ler_sensores(p1, p2):
    global pressao_estatica
    if p2 > 0:
        pressao_estatica = p2   # D1
    else:
        pressao_estatica = p1   # D2
