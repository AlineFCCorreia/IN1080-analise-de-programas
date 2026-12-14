import controle


def test_sem_falha():
    controle.ciclo(False)

def test_com_falha():
    controle.ciclo(True)
