# Componente: sensores
class Sensor:
    def __init__(self):
        self.valor = 101.3

    def ler(self):
        print("leitura", self.valor)


radar = Sensor()


def criar():
    return Sensor()             # R1 (fabrica: devolve o objeto)
