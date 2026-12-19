# Componente: controle
# ACOPLAMENTOS ESPERADOS (definicoes de Jin & Offutt, 1998)
#   Controle: C1  controle -> velocidade  (chamada de calcular)
#   Dados (parametro, last-def-before-call -> first-use-in-callee):
#     P1  controle -> velocidade  argumento 120.0 (D1) -> pressao_total em U1
#     P2  controle -> velocidade  argumento 101.3 (D2) -> pressao_estatica em U1
#   Dados (retorno, last-def-before-return -> first-use-after-call):
#     R2 -> uso de v no print  (velocidade -> controle)
#   NAO ESPERADO: pares com U2, porque so o PRIMEIRO uso conta; 
#   e R1, porque 120.0 < 101.3 e sempre falso a partir de ciclo() (R1 nunca executa).
import velocidade


def ciclo():
    v = velocidade.calcular(120.0, 101.3)   # C1, D1, D2
    print(v)                                # primeiro uso do retorno


if __name__ == "__main__":
    ciclo()
