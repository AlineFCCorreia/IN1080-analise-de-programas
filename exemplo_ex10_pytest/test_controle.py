# Testes do ex10 com pytest: cada teste é uma invocação de ciclo(c1, c2) a partir do estado inicial.
# Os quatro testes dão 100% de cobertura de controle (e de MC/DC em despachar),
# mas só cobrem 2 dos 6 pares da global sensores.limite: nenhum escreve (func_a/func_b)
# e depois lê (func_c/func_d) na mesma invocação.
import importlib

import controle
import sensores


def setup_function():
    importlib.reload(sensores)        # cada teste parte do estado inicial (limite = 100)


def test_a_a():
    controle.ciclo(1, 1)


def test_b_b():
    controle.ciclo(2, 2)


def test_c_c():
    controle.ciclo(3, 3)


def test_d_d():
    controle.ciclo(4, 4)
