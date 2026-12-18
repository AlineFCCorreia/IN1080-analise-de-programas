# Cobertura de acoplamento de dados (por enquanto, só global): LastDef sobre os eventos do DynaPyt.
from data_coupling import run_data_analysis
from instrumentation import prepare, run_dynapyt, ROOT

def global_coverage(example):
    """Cobertura de dados (global): quais pares estáticos a suíte exercitou. (LastDef)."""
    static = {(var, d, u) for tipo, var, d, u in run_data_analysis(example) if tipo == "global"}
    if not static:
        return set(), set()
    def_var = {d: var for var, d, u in static}      # onde há escrita de global -> qual variável
    use_var = {u: var for var, d, u in static}      # onde há leitura de global -> qual variável

    dest = prepare(example)
    events = run_dynapyt(dest, "dynamic_globals.DynamicGlobals")

    last_def = {}                                   # variável -> onde foi escrita por último
    dynamic = set()
    for kind, where in events:
        if kind == "write" and where in def_var:
            last_def[def_var[where]] = where          # guarda onde foi a escrita
        elif kind == "read" and where in use_var:
            var = use_var[where]
            if var in last_def:
                dynamic.add((var, last_def[var], where))   # o par: (variável, última escrita, esta leitura)

    covered = static & dynamic
    not_covered = static - dynamic
    return covered, not_covered