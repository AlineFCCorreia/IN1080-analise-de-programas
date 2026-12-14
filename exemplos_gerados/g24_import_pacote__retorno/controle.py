# Componente: controle
# GERADO por gerar_combinacoes.py: import = import_pacote, lugar da chamada = retorno
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> app.sensores.calibrar
#   Dados: R1 retorno de app.sensores.calibrar -> U1 (linha da chamada)
import app.sensores


def ciclo():
    return app.sensores.calibrar()       # C1, U1 (repasse)
