# Componente: controle
# Ponto de entrada: ciclo(). Gabarito completo em gabarito.json.
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores (import feito DENTRO da funcao)
#   Dados: nenhum (as funcoes nao recebem argumentos e o retorno nao e usado, pronto() nao e chamado).
def ciclo():
    import sensores
    sensores.calibrar()     # C1


if __name__ == "__main__":
    ciclo()
