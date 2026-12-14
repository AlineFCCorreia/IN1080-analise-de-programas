# Componente: app.controle
# GERADO por gerar_combinacoes.py: import = relativo, lugar da chamada = modulo
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 app.controle -> app.sensores.calibrar
#   Dados: nenhum (o retorno e descartado)
from .sensores import calibrar


calibrar()                  # C1


def ciclo():
    pass
