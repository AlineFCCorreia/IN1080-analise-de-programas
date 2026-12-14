# Componente: controle
# GERADO por gerar_combinacoes.py: import = from, lugar da chamada = condicao
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores.calibrar
#   Dados: R1 retorno de sensores.calibrar -> U1 (linha da chamada)
from sensores import calibrar


def ciclo():
    if calibrar():          # C1, U1
        pass
