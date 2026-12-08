# Componente: sensores
def _filtrar(x):
    return x * 0.9            # chamada interna: NAO e acoplamento


def ler():
    bruto = 100.0
    return _filtrar(bruto)    # forma A: retorna a chamada interna direto


def ler_b():
    bruto = 100.0
    y = _filtrar(bruto)       # forma B: guarda em variavel antes de retornar
    return y
