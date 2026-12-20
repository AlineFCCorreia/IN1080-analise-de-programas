# Componente: controle
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores, C2 controle -> velocidade
#   Dados (colecao, FORA DO ESCOPO): G1 sensores.ler D1 -> velocidade.calcular U1.
#     O valor passa pelo conteudo de sensores.estado; a variavel nunca e reatribuida.
#   NAO ESPERADO: D0 -> U1 (ler sempre escreve antes da leitura).
import sensores
import velocidade


def ciclo(p):
    sensores.ler(p)                # C1
    return velocidade.calcular()   # C2


if __name__ == "__main__":
    import importlib
    for p in [10.0, 20.0]:
        importlib.reload(sensores)
        print(ciclo(p))
