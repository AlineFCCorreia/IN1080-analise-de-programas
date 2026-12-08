# Componente: sensores (escritor e dono da global)
limite = 100          # D0 (valor inicial)


def func_a():
    global limite
    limite = 50       # D1


def func_b():
    global limite
    limite = 80       # D2
