import filtro
import velocidade


def ciclo(p):
    filtro.registrar(p)
    return velocidade.calcular()


if __name__ == "__main__":
    print(ciclo(10.0))
