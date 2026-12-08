# Componente: filtro (fecha o ciclo: importa sensores, que importa velocidade,
# que importa filtro)
import sensores


def suavizar(x, voltas):
    return sensores.processar(x * 0.5, voltas - 1)   # C4
