# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS (casos para mostrar LIMITACOES)
#   Dentro do escopo:
#     Controle: C1 controle -> sensores (chamada direta de aplicar)
#     Dados (parametro): funcao e valor (101.3) -> uso em aplicar
#     Dados (retorno): return de aplicar -> uso no print
#   Fora do escopo (a analise NAO deve encontrar; contam como falso negativo):
#     Controle: sensores -> velocidade, chamada indireta via callback
#     Controle: controle -> velocidade, chamada dinamica via getattr
#     Dados (callback): valor -> pressao; return de calcular -> return de aplicar
#     Dados (getattr):  50.0 -> pressao; return de calcular -> uso no print
#
# Estes casos entram no oraculo para medir onde a ferramenta falha.
import sensores
import velocidade


def ciclo():
    print(sensores.aplicar(velocidade.calcular, 101.3))   # callback
    f = getattr(velocidade, "calcular")                   # chamada dinamica
    print(f(50.0))


if __name__ == "__main__":
    ciclo()
