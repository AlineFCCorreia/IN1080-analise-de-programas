# Componente: controle
# Ponto de entrada: ciclo(c1, c2). Gabarito completo em gabarito.json.
# Adaptado de Wu et al. (2025, Tabelas 8-10): a global e escrita por func_a/func_b
# e lida por func_c/func_d; os pares escritor -> leitor so acontecem quando duas
# chamadas de despachar ocorrem em sequencia na mesma invocacao de ciclo.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1..C4 controle -> sensores/velocidade (um por call site em despachar)
#   Dados (global sensores.limite, todos os usos alcancaveis):
#     G1 D1->U1, G2 D1->U2, G3 D2->U1, G4 D2->U2   (sensores -> velocidade)
#     G5 D0->U1, G6 D0->U2                         (valor inicial, mesmo sentido)
#
# SUITE: ciclo(1,1), ciclo(2,2), ciclo(3,3), ciclo(4,4), cada uma partindo do
# estado inicial dos modulos. Executa todas as linhas e da 100% de MC/DC em
# despachar, mas cobre 0 dos 4 pares G1-G4.
import importlib

import sensores
import velocidade


def despachar(cmd):
    if cmd == 1:
        sensores.func_a()        # C1
    elif cmd == 2:
        sensores.func_b()        # C2
    elif cmd == 3:
        velocidade.func_c()      # C3
    else:
        velocidade.func_d()      # C4


def ciclo(c1, c2):
    despachar(c1)
    despachar(c2)


if __name__ == "__main__":
    for c1, c2 in [(1, 1), (2, 2), (3, 3), (4, 4)]:
        # A semantica e UMA invocacao de ciclo a partir do estado inicial.
        # Sem o reload, a global sobreviveria entre testes e o par D2 -> U1
        # apareceria coberto por duas invocacoes, fora da semantica adotada.
        importlib.reload(sensores)
        ciclo(c1, c2)
