# Componente: controle
# GERADO por gerar_combinacoes.py: import = import, lugar da chamada = retorno
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores.calibrar
#   Dados: R1 retorno de sensores.calibrar -> U1 (linha da chamada)
import sensores


def ciclo():
    return sensores.calibrar()       # C1, U1 (repasse)
