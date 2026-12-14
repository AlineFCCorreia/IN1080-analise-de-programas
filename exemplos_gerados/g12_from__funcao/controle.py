# Componente: controle
# GERADO por gerar_combinacoes.py: import = from, lugar da chamada = funcao
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores.calibrar
#   Dados: nenhum (o retorno e descartado)
from sensores import calibrar


def ciclo():
    calibrar()              # C1
