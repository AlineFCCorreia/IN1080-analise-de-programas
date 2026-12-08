# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores, C2 sensores -> velocidade
#   Dados (parametro, sempre entre quem chama e quem e chamado):
#     P1  controle -> sensores    argumento 101.3 (D1) -> uso de valor no repasse (U1)
#     P2  sensores -> velocidade  parametro formal valor (D2) -> primeiro uso de pressao (U2)
#   Dados (retorno):
#     R1  velocidade -> sensores  return de calcular -> return de processar
#     R2  sensores -> controle    return de processar -> uso no print
#   NAO ESPERADO: controle -> velocidade (nao ha acoplamento transitivo).
#
# DECISAO: na taxonomia de Jin & Offutt (1998, nivel 11) isto e tramp coupling:
# sensores repassa valor sem le-lo nem altera-lo. Na nossa regra, o repasse em
# calcular(valor) conta como uso em sensores e a assinatura def processar(valor)
# conta como definicao local, entao a cadeia vira dois pares diretos (A->B, B->C).
# Do mesmo modo, return velocidade.calcular(valor) e uso do retorno recebido e
# definicao do retorno enviado a controle.
import sensores


def ciclo():
    print(sensores.processar(101.3))   # C1, D1, uso do retorno


if __name__ == "__main__":
    ciclo()
