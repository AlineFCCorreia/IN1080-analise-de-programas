# Componente: controle
# GERADO por gerar_combinacoes.py: import = from_pacote_modulo, lugar da chamada = funcao
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> app.sensores.calibrar
#   Dados: nenhum (o retorno e descartado)
from app import sensores


def ciclo():
    sensores.calibrar()              # C1
