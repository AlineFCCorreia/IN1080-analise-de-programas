# Componente: controle
# ACOPLAMENTOS ESPERADOS (definicoes de Jin & Offutt, 1998)
#   Controle: C1  controle -> sensores  (chamada de ler_modo)
#   Dados (retorno, last-def-before-return -> first-use-after-call):
#     R1 -> U1   sensores -> controle   ("DEGRADADO" usado no if)
#     R2 -> U1   sensores -> controle   ("NORMAL" usado no if)
#   Dados (parametro): argumento falha -> primeiro uso de falha no if de ler_modo
#
# DECISAO TOMADA: retorno e acoplamento de DADOS, mesmo quando o uso e uma
# decisao (if). Jin & Offutt incluem esse caso (control coupling) dentro de
# parameter coupling.
import sensores


def ciclo(falha):
    modo = sensores.ler_modo(falha)   # C1
    if modo == "DEGRADADO":           # U1 (primeiro uso do retorno)
        print("reduzir potencia")
    else:
        print("operacao normal")


if __name__ == "__main__":
    ciclo(True)
    ciclo(False)
