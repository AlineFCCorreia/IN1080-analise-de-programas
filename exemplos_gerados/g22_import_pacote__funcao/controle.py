# Componente: controle
# GERADO por gerar_combinacoes.py: import = import_pacote, lugar da chamada = funcao
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> app.sensores.calibrar
#   Dados: nenhum (o retorno e descartado)
import app.sensores


def ciclo():
    app.sensores.calibrar()              # C1
