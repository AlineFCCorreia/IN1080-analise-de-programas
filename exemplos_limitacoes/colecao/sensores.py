# Componente: sensores (dono do dicionario)
estado = {"pressao": 0.0}       # D0: cria o dicionario


def ler(p):
    estado["pressao"] = p       # D1: escreve DENTRO do dicionario
