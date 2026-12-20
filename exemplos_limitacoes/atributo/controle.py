import sensores
import velocidade


def ciclo(p):
    sensores.ler(p)
    return velocidade.calcular()


if __name__ == "__main__":
    print(ciclo(10.0))
