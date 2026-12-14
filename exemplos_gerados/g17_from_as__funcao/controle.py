# Componente: controle
# GERADO por gerar_combinacoes.py: import = from_as, lugar da chamada = funcao
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores.calibrar
#   Dados: nenhum (o retorno e descartado)
from sensores import calibrar as c


def ciclo():
    c()              # C1
