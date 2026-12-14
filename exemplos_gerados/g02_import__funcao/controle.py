# Componente: controle
# GERADO por gerar_combinacoes.py: import = import, lugar da chamada = funcao
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores.calibrar
#   Dados: nenhum (o retorno e descartado)
import sensores


def ciclo():
    sensores.calibrar()              # C1
