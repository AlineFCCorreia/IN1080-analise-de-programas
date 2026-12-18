# Análise do DynaPyt: registra cada escrita e cada leitura de atributo, na ordem em que acontecem.
import json
import os
from pathlib import Path

import libcst.matchers as m
from dynapyt.analyses.BaseAnalysis import BaseAnalysis
from dynapyt.utils.nodeLocator import get_parent_by_type
from dynamic_calls import module_name


class DynamicGlobals(BaseAnalysis):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.events = []

    def where(self, dyn_ast, iid):
        """Onde está o nó: 'sensores.func_a:L7' (igual ao pre_call do dynamic_calls)."""
        ast, iids = self._get_ast(dyn_ast)
        location = iids.iid_to_location[iid]
        origin = module_name(dyn_ast.replace(".py.orig", ".py"), os.environ["ROOT"])
        func = get_parent_by_type(ast, location, m.FunctionDef())
        if func:
            origin = f"{origin}.{func.name.value}"
        return f"{origin}:L{location.start_line}"

    def write(self, dyn_ast, iid, old_vals, new_val):          # toda atribuição
        self.events.append(["write", self.where(dyn_ast, iid)])

    def read_attribute(self, dyn_ast, iid, base, name, val):   # todo x.y lido
        self.events.append(["read", self.where(dyn_ast, iid)])

    def end_execution(self):
        Path(os.environ["OUTPUT"]).write_text(json.dumps(self.events), encoding="utf-8")