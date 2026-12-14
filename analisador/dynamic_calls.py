

# Análise do DynaPyt: guarda cada chamada que aconteceu como um par (de, para).
import json
import os
from pathlib import Path

import libcst.matchers as m
from dynapyt.analyses.BaseAnalysis import BaseAnalysis
from dynapyt.utils.nodeLocator import get_parent_by_type


def module_name(file, folder):
    rel = Path(file).resolve().relative_to(Path(folder).resolve())
    no_py = rel.with_suffix("")
    name =  ".".join(no_py.parts)
    return name


class DynamicCalls(BaseAnalysis):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.pairs = []


    def pre_call(self, dyn_ast, iid, function, pos_args, kw_args):
        ast, iids = self._get_ast(dyn_ast)
        location = iids.iid_to_location[iid]    # onde esta a chamada

        file = dyn_ast.replace(".py.orig", ".py") 
        origin = module_name(file, os.environ["ROOT"])

        func = get_parent_by_type(ast, location, m.FunctionDef())

        if func:
            origin = f"{origin}.{func.name.value}"

        module = getattr(function, "__module__", None)
        name = getattr(function, "__qualname__", None)

        if module is None or name is None:              # chamadas do próprio Python, sem módulo
            return

        
        self.pairs.append({
            "from": f"{origin}:L{location.start_line}",               # a linha
            "to": f"{module}.{name}",
        })

    def end_execution(self):
        Path(os.environ["OUTPUT"]).write_text(json.dumps(self.pairs, indent=1), encoding="utf-8")