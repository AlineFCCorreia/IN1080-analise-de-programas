# Componente: controle
# GERADO por gerar_combinacoes.py: import = import_pacote, lugar da chamada = condicao
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> app.sensores.calibrar
#   Dados: R1 retorno de app.sensores.calibrar -> U1 (linha da chamada)
import app.sensores


def ciclo():
    if app.sensores.calibrar():          # C1, U1
        pass
