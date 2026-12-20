class Estado:
    pressao = 0.0


estado = Estado()               # D0


def ler(p):
    estado.pressao = p          # D1: escreve num atributo do objeto
