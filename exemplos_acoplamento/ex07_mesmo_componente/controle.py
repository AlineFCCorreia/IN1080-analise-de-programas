# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores (ler), C2 controle -> sensores (ler_b)
#   Dados (retorno): sensores._filtrar:L3 -> controle.ciclo, uma vez por chamada.
#     O resultado de uma chamada interna e transparente: herda as definicoes
#     que os return de _filtrar podem devolver. Por isso as formas A
#     (return _filtrar(bruto)) e B (y = _filtrar(bruto); return y) dao o mesmo
#     par, apontando para a expressao x * 0.9 em _filtrar.
#     (Com --internas opaca: a chamada interna vira a definicao; aponta sensores.ler:L8
#     e sensores.ler_b:L13, e o oraculo mede a perda.)
#   NAO ESPERADO: ler -> _filtrar, porque as duas funcoes estao no mesmo componente.
import sensores


def ciclo():
    print(sensores.ler())       # C1, uso do retorno (forma A)
    print(sensores.ler_b())     # C2, uso do retorno (forma B)


if __name__ == "__main__":
    ciclo()
