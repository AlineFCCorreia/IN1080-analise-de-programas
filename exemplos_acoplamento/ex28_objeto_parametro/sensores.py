# Componente: sensores
class Sensor:
    def __init__(self):
        self.valor = 101.3       # O1 (definicao: ultima escrita no objeto antes de voltar)

    def ler(self):
        print("leitura", self.valor)


radar = Sensor()


def criar():
    return Sensor()             # nao chamado neste exemplo
