# Componente: sensores
def ler_modo(falha):
    if falha:
        return "DEGRADADO"     # R1
    return "NORMAL"            # R2
