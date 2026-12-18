# analisador/utils.py
# Auxiliares usadas por vários arquivos do analisador.
from pathlib import Path


def is_test_file(path):
    """Arquivos de teste não são código do projeto: test_x.py, x_test.py e conftest.py."""
    name = Path(path).name
    return name.startswith("test_") or name.endswith("_test.py") or name == "conftest.py"