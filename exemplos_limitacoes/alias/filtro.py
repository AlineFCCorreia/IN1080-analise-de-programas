import sensores


def registrar(p):
    lista = sensores.leituras   # alias: lista e sensores.leituras sao o mesmo objeto
    lista.append(p)             # D1: escreve pelo alias
