# Componente: sensores
class Sensor:
    def __init__(self):
        self.valor = 101.3

    def ler(self):
        print("leitura", self.valor)


radar = Sensor()                # G1 (definicao da global)


def criar():
    return Sensor()             # R1 (fabrica: devolve o objeto)
