# Componente: controle
# GERADO por gerar_combinacoes.py: import = import_as, lugar da chamada = funcao
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores.calibrar
#   Dados: nenhum (o retorno e descartado)
import sensores as s


def ciclo():
    s.calibrar()              # C1
