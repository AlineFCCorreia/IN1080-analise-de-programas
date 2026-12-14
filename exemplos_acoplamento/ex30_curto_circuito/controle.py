# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores.ler (NAO coberto: pronto e True, o `or` nem chama ler;
#                a LINHA executa, mas a CHAMADA nao acontece)
#             C2 controle -> velocidade.reduzir (coberto)
#   Dados: R1 retorno de ler -> uso no `or` (NAO coberto, pelo mesmo motivo).
# SUITE: ciclo()
import sensores
import velocidade


def ciclo():
    pronto = True
    if pronto or sensores.ler():    # C1 (nao coberto), U1
        velocidade.reduzir()        # C2


if __name__ == "__main__":
    ciclo()
