# Componente: controle
# GERADO por gerar_combinacoes.py: import = from_pacote_modulo, lugar da chamada = condicao
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> app.sensores.calibrar
#   Dados: R1 retorno de app.sensores.calibrar -> U1 (linha da chamada)
from app import sensores


def ciclo():
    if sensores.calibrar():          # C1, U1
        pass
