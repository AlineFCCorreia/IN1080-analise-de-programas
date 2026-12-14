# Componente: app.radar
from .sensores import calibrar


def medir():
    calibrar()              # C2 (import relativo com nome de modulo)
