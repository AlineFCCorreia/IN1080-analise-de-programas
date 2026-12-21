# Componente: module1 (dono da global)
# Traduzido de um exemplo de acoplamento em C (module1.c).
global_var_module1 = 0          # D0: inicializa a global


def inc_global_var():
    global global_var_module1
    global_var_module1 += 1     # D1: escreve com atribuicao composta
    print("inc =", global_var_module1)
