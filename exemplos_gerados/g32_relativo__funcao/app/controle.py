# Componente: app.controle
# GERADO por gerar_combinacoes.py: import = relativo, lugar da chamada = funcao
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 app.controle -> app.sensores.calibrar
#   Dados: nenhum (o retorno e descartado)
from .sensores import calibrar


def ciclo():
    calibrar()              # C1
