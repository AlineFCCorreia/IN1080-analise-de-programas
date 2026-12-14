# Componente: controle
# GERADO por gerar_combinacoes.py: import = import_as, lugar da chamada = argumento
# ACOPLAMENTOS ESPERADOS
#   Controle: C1 controle -> sensores.calibrar
#   Dados: R1 retorno de sensores.calibrar -> U1 (linha da chamada)
import sensores as s


def ciclo():
    print(s.calibrar())       # C1, U1
