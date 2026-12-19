# Componente: controle
# ACOPLAMENTOS ESPERADOS
#   Controle: C1  controle -> sensores  | saida: controle.ciclo:L9 -> sensores.calibrar (chamada de calibrar, o retorno nao gera par separado)
#   Dados:    nenhum (sem argumentos, sem valor de retorno usado)
import sensores


def ciclo():
    sensores.calibrar()          # C1


if __name__ == "__main__":
    ciclo()
