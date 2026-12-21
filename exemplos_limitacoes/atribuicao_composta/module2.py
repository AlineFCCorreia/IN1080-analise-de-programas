# Componente: module2
# Traduzido de um exemplo de acoplamento em C (module2.c): o scanf virou o
# parametro v, e o ponteiro ref virou um par (alvo, nome) que diz onde escrever.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 main:L15 -> inc_global_var; C2 main:L22 -> inc_global_var (so se v for par)
#   Dados (global): G1 D1 (module1:L8) -> U1 (L18); G2 D1 -> U2 (L34).
#     A escrita D1 usa +=, que a ferramenta nao reconhece como escrita.
#   Dados (aliasing, FORA DO ESCOPO): escrita pelo "ponteiro" (L32) -> U2, se v for impar.
#   NAO ESPERADO: D0 -> U1 e D0 -> U2 (main sempre chama inc_global_var antes de ler).
import module1


def main(v):
    local_var = [4]
    module1.inc_global_var()                        # C1

    ref = None
    if module1.global_var_module1 == 1:             # U1
        if v < 0:
            v = -1 * v
        if v % 2 == 0:
            module1.inc_global_var()                # C2
            ref = (local_var, 0)                    # ref = &local_var
        else:
            ref = (module1, "global_var_module1")   # ref = &global_var_module1

    if ref is not None:
        alvo, nome = ref
        if isinstance(alvo, list):
            alvo[nome] += 1
        else:
            setattr(alvo, nome, getattr(alvo, nome) + 1)   # (*ref)++

    print("global_var_module1 =", module1.global_var_module1)   # U2


if __name__ == "__main__":
    import importlib
    for v in [2, 3]:
        importlib.reload(module1)
        main(v)
