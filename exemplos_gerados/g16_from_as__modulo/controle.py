# Componente: controle
# GERADO por gerar_combinacoes.py: import = from_as, lugar da chamada = modulo
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores.calibrar
#   Dados: nenhum (o retorno e descartado)
from sensores import calibrar as c


c()                  # C1


def ciclo():
    pass
