# Amostra de pares de dados (estudo_fire, semente 42)

Veredito: **V** (verdadeiro: a definição chega ao uso por um caminho viável), **F** (falso, com a causa) ou **?** (depende de entrada).

**Resultado:** pela definição de Jin & Offutt (o par inclui o nó da última definição), 18 de 25 (72%) corretos.
Outros 4 (P4 a P7) ligam as funções certas pela variável certa, mas apontam a linha errada como definição
(fluxo existe em 22 de 25, 88%). Os 3 falsos (R1, R4, R6) são de retorno: 2 por caminho inviável e 1 por uso
em ramo exclusivo (ausência de CFG).

## parametro (7 de 112)

### P1. `available_space`: fire.helptext._CreateArgItem:L443 → fire.formatting.EllipsisTruncate:L72
- def `fire/helptext.py:443`: `available_space = max_str_length - len(arg_type)`
- uso `fire/formatting.py:72`: `if available_space < len(ELLIPSIS):`
- veredito: V
- causa / observação:

### P2. `component`: fire.core.Fire:L153 → fire.helptext.HelpText:L63
- def `fire/core.py:153`: `result = component_trace.GetResult()`
- uso `fire/helptext.py:63`: `info = inspectutils.Info(component)`
- veredito: V
- causa / observação: `result` (L153) é passado como `component`

### P3. `component`: fire.helptext._DescriptionSection:L142 → fire.custom_descriptions.NeedsCustomDescription:L61
- def `fire/helptext.py:142`: `def _DescriptionSection(component, info) -> tuple[str, str] | None:`
- uso `fire/custom_descriptions.py:61`: `type_ = type(component)`
- veredito: V
- causa / observação: parâmetro de `_DescriptionSection` repassado

### P4. `component`: fire.helptext._GetActionsGroupedByKind:L390 → fire.value_types.IsCommand:L32
- def `fire/helptext.py:390`: `if value_types.IsCommand(member):`
- uso `fire/value_types.py:32`: `return inspect.isroutine(component) or inspect.isclass(component)`
- veredito: F pelo par exato (fluxo existe; linha da def errada)
- causa / observação: `member` vem do `for` da L386; `last_def` não reconhece variável de laço e usa a linha da chamada

### P5. `component`: fire.helptext._MakeUsageDetailsSection:L586 → fire.custom_descriptions.NeedsCustomDescription:L61
- def `fire/helptext.py:586`: `elif custom_descriptions.NeedsCustomDescription(member):`
- uso `fire/custom_descriptions.py:61`: `type_ = type(component)`
- veredito: F pelo par exato (fluxo existe; linha da def errada)
- causa / observação: `member` vem do `for` da L579; mesma causa

### P6. `name`: fire.core._DictAsString:L321 → fire.completion.MemberVisible:L307
- def `fire/core.py:321`: `if completion.MemberVisible(result, key, value,`
- uso `fire/completion.py:307`: `if isinstance(name, str) and name.startswith('__'):`
- veredito: F pelo par exato (fluxo existe; linha da def errada)
- causa / observação: `key` vem da compreensão da L320; mesma causa

### P7. `text`: fire.helptext._CreateArgItem:L444 → fire.formatting.EllipsisTruncate:L75
- def `fire/helptext.py:444`: `arg_type = (`
- uso `fire/formatting.py:75`: `if len(text) <= available_space:`
- veredito: F pelo par exato (fluxo existe; linha da def errada)
- causa / observação: a última def de `arg_type` é L442; L444 é a atribuição que recebe o resultado da própria chamada (L445)

## retorno (7 de 175)

### R1. `Decode`: fire.console.encoding.Decode:L62 → fire.console.console_attr_os._GetTermSizeTput:L127
- def `fire/console/encoding.py:62`: `string = str(data)`
- uso `fire/console/console_attr_os.py:127`: `cols = int(output)`
- veredito: F
- causa / observação: caminho inviável: `check_output` (console_attr_os L125) sempre devolve bytes, então L62 (`str(data)`) nunca roda

### R2. `Decode`: fire.console.encoding.Decode:L70 → fire.console.console_attr_os._GetKeyChar:L249
- def `fire/console/encoding.py:70`: `return string.decode('ascii')`
- uso `fire/console/console_attr_os.py:249`: `return encoding.Decode(msvcrt.getch())`
- veredito: V
- causa / observação: `msvcrt.getch()` devolve bytes ascii, que passam pela L70

### R3. `Decode`: fire.console.encoding.Decode:L87 → fire.console.console_attr.SafeText:L746
- def `fire/console/encoding.py:87`: `return string.decode('utf8')`
- uso `fire/console/console_attr.py:746`: `string.encode(encoding)`
- veredito: V
- causa / observação: bytes utf8 não ascii chegam à L87; uso em `string.encode` na L746

### R4. `GetSummary`: fire.custom_descriptions.GetSummary:L134 → fire.helptext._DescriptionSection:L161
- def `fire/custom_descriptions.py:134`: `return CUSTOM_DESC_SUM_FN_DICT[obj_type_name][0](obj, available_space,`
- uso `fire/helptext.py:161`: `summary = _GetSummary(info)`
- veredito: F
- causa / observação: sem CFG: L161 está no `else`, exclusivo do `if` que chama `GetSummary` (L157); o uso real é L163

### R5. `MemberVisible`: fire.completion.MemberVisible:L308 → fire.core._DictAsString:L333
- def `fire/completion.py:308`: `return False`
- uso `fire/core.py:333`: `if completion.MemberVisible(result, key, value, class_attrs=class_attrs,`
- veredito: V
- causa / observação: chave de dict com `__` leva ao `return False` da L308

### R6. `MemberVisible`: fire.completion.MemberVisible:L335 → fire.core._DictAsString:L333
- def `fire/completion.py:335`: `return False`
- uso `fire/core.py:333`: `if completion.MemberVisible(result, key, value, class_attrs=class_attrs,`
- veredito: F
- causa / observação: caminho inviável: L335 exige `isclass(component)`, mas em `_DictAsString` o `component` é um dict

### R7. `VisibleMembers`: fire.completion.VisibleMembers:L367 → fire.helptext._GetActionsGroupedByKind:L386
- def `fire/completion.py:367`: `return [`
- uso `fire/helptext.py:386`: `for member_name, member in members:`
- veredito: V
- causa / observação:

## global (11 de 11)

### G1. `fire.decorators.ACCEPTS_POSITIONAL_ARGS`: fire.decorators:L26 → fire.core._ParseArgs:L790
- def `fire/decorators.py:26`: `ACCEPTS_POSITIONAL_ARGS = 'ACCEPTS_POSITIONAL_ARGS'`
- uso `fire/core.py:790`: `accepts_positional_args = metadata.get(decorators.ACCEPTS_POSITIONAL_ARGS)`
- veredito: V
- causa / observação: constante de módulo, definida no import e nunca redefinida

### G2. `fire.decorators.ACCEPTS_POSITIONAL_ARGS`: fire.decorators:L26 → fire.helptext._ArgsAndFlagsSections:L197
- def `fire/decorators.py:26`: `ACCEPTS_POSITIONAL_ARGS = 'ACCEPTS_POSITIONAL_ARGS'`
- uso `fire/helptext.py:197`: `accepts_positional_args = metadata.get(decorators.ACCEPTS_POSITIONAL_ARGS)`
- veredito: V
- causa / observação: constante de módulo, definida no import e nunca redefinida

### G3. `fire.decorators.ACCEPTS_POSITIONAL_ARGS`: fire.decorators:L26 → fire.helptext._GetArgsAndFlagsString:L337
- def `fire/decorators.py:26`: `ACCEPTS_POSITIONAL_ARGS = 'ACCEPTS_POSITIONAL_ARGS'`
- uso `fire/helptext.py:337`: `accepts_positional_args = metadata.get(decorators.ACCEPTS_POSITIONAL_ARGS)`
- veredito: V
- causa / observação: constante de módulo, definida no import e nunca redefinida

### G4. `fire.decorators.ACCEPTS_POSITIONAL_ARGS`: fire.decorators:L26 → fire.helptext._GetCallableUsageItems:L709
- def `fire/decorators.py:26`: `ACCEPTS_POSITIONAL_ARGS = 'ACCEPTS_POSITIONAL_ARGS'`
- uso `fire/helptext.py:709`: `accepts_positional_args = metadata.get(decorators.ACCEPTS_POSITIONAL_ARGS)`
- veredito: V
- causa / observação: constante de módulo, definida no import e nunca redefinida

### G5. `fire.decorators.FIRE_PARSE_FNS`: fire.decorators:L25 → fire.core._ParseValue:L981
- def `fire/decorators.py:25`: `FIRE_PARSE_FNS = 'FIRE_PARSE_FNS'`
- uso `fire/core.py:981`: `parse_fns = metadata.get(decorators.FIRE_PARSE_FNS)`
- veredito: V
- causa / observação: constante de módulo, definida no import e nunca redefinida

### G6. `fire.formatting.ELLIPSIS`: fire.formatting:L21 → fire.custom_descriptions.GetStringTypeDescription:L115
- def `fire/formatting.py:21`: `ELLIPSIS = '...'`
- uso `fire/custom_descriptions.py:115`: `TWO_DOUBLE_QUOTES) + len(formatting.ELLIPSIS)`
- veredito: V
- causa / observação: constante de módulo, definida no import e nunca redefinida

### G7. `fire.formatting.ELLIPSIS`: fire.formatting:L21 → fire.custom_descriptions.GetStringTypeSummary:L90
- def `fire/formatting.py:21`: `ELLIPSIS = '...'`
- uso `fire/custom_descriptions.py:90`: `additional_len_needed = len(TWO_DOUBLE_QUOTES) + len(formatting.ELLIPSIS)`
- veredito: V
- causa / observação: constante de módulo, definida no import e nunca redefinida

### G8. `fire.trace.CALLED_CALLABLE`: fire.trace:L35 → fire.core._CallAndUpdateTrace:L697
- def `fire/trace.py:35`: `CALLED_CALLABLE = 'Called callable'`
- uso `fire/core.py:697`: `action = trace.CALLED_CALLABLE`
- veredito: V
- causa / observação: constante de módulo, definida no import e nunca redefinida

### G9. `fire.trace.CALLED_ROUTINE`: fire.trace:L34 → fire.core._CallAndUpdateTrace:L695
- def `fire/trace.py:34`: `CALLED_ROUTINE = 'Called routine'`
- uso `fire/core.py:695`: `action = trace.CALLED_ROUTINE`
- veredito: V
- causa / observação: constante de módulo, definida no import e nunca redefinida

### G10. `fire.trace.INSTANTIATED_CLASS`: fire.trace:L33 → fire.core._CallAndUpdateTrace:L693
- def `fire/trace.py:33`: `INSTANTIATED_CLASS = 'Instantiated class'`
- uso `fire/core.py:693`: `action = trace.INSTANTIATED_CLASS`
- veredito: V
- causa / observação: constante de módulo, definida no import e nunca redefinida

### G11. `fire.value_types.VALUE_TYPES`: fire.value_types:L22 → fire.core._PrintResult:L268
- def `fire/value_types.py:22`: `VALUE_TYPES = (bool, str, bytes, int, float, complex,`
- uso `fire/core.py:268`: `elif isinstance(result, value_types.VALUE_TYPES):`
- veredito: V
- causa / observação: constante de módulo, definida no import e nunca redefinida
