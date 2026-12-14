# Componente: app.controle
# GERADO por gerar_combinacoes.py: import = relativo, lugar da chamada = condicao
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 app.controle -> app.sensores.calibrar
#   Dados: R1 retorno de app.sensores.calibrar -> U1 (linha da chamada)
from .sensores import calibrar


def ciclo():
    if calibrar():          # C1, U1
        pass
