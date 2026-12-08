# Componente: velocidade
import estado


def fator():
    if estado.modo == "DEGRADADO":   # U1
        return 0.5                   # R1
    return 1.0                       # R2
