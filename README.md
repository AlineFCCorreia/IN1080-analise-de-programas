# Acoplamento de controle e de dados entre módulos Python

Ferramenta que encontra os **acoplamentos entre módulos** de um programa Python
e mede **quais deles os testes exercitam**, como pede o objetivo 6.4.4.d da
DO-178C (cobertura de acoplamento de controle e de dados).

Trabalho da disciplina IN1080 – Análise de Programas (CIn/UFPE).

## O que ela faz

| | o que é | como |
|---|---|---|
| **Acoplamento de controle** | o módulo A chama uma função do módulo B | estática (tree-sitter) |
| **Acoplamento de dados** | um valor definido em A é usado em B: por **parâmetro**, por **retorno** ou por **variável global** (pares def-uso de Jin & Offutt) | estática (tree-sitter) |
| **Cobertura** | quais desses pares aconteceram ao rodar os testes | dinâmica (DynaPyt) |

Exemplo de saída (acoplamento de controle):
```
controle.ciclo:L12 -> sensores.ler
```
= na linha 12 de `controle.py`, dentro de `ciclo`, há uma chamada a `ler` de `sensores.py`.

## Instalação

Requer Python 3.13 (testado no Windows 11).

```
python -m venv .venv
.venv\Scripts\activate          # Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
```

## Como rodar

Todos os comandos são executados a partir da raiz do repositório.

### Avaliação completa
Compara a ferramenta com os gabaritos dos exemplos (controle, cobertura de
controle, dados e cobertura de globais):
```
python analisador/evaluate.py
```

### Acoplamento estático (não executa nada)
```
python analisador/control_coupling.py              # todos os exemplos
python analisador/control_coupling.py <pasta>      # um exemplo ou um projeto
python analisador/data_coupling.py                 # todos os exemplos
python analisador/data_coupling.py <pasta>
```

### Cobertura de controle (instrumenta com DynaPyt e executa)
```
python analisador/control_coverage.py                    # as duas pastas de exemplos
python analisador/control_coverage.py <pasta_de_exemplos> # todos os exemplos dela, com total
python analisador/control_coverage.py <exemplo>          # um exemplo
python analisador/control_coverage.py exemplo_pytest     # um projeto com testes pytest
```
A pasta é executada se tiver testes (`test_*.py`, `*_test.py`, `tests/`),
rodados com pytest, ou um `gabarito.json` com o campo `suite`.
A cópia instrumentada fica em `_instrumentado/`; o código original não é alterado.
Cada execução tem limite de 600 s (projetos grandes: ver o estudo de caso).

### Cobertura de globais
```
python analisador/data_coverage.py              # as duas pastas de exemplos
python analisador/data_coverage.py <pasta>      # um exemplo, um projeto ou uma pasta de exemplos
```

### Gerar os exemplos combinados
```
python gerar_combinacoes.py      # apaga e recria exemplos_gerados/
```

## Estrutura

```
analisador/
  control_coupling.py   acoplamento de controle (estático)
  data_coupling.py      acoplamento de dados: parâmetro, retorno, global (estático)
  dynamic_calls.py      análise DynaPyt: registra as chamadas que aconteceram
  dynamic_globals.py    análise DynaPyt: registra escritas/leituras de globais
  instrumentation.py    copia, instrumenta e executa com DynaPyt
  control_coverage.py   cobertura de controle (estático × dinâmico)
  data_coverage.py      cobertura de globais
  evaluate.py           compara tudo com os gabaritos
  utils.py
exemplos_acoplamento/   32 exemplos revisados à mão, cada um com gabarito.json
exemplos_gerados/       35 exemplos gerados (7 formas de import × 5 lugares da chamada)
exemplo_pytest/         exemplo com suíte pytest
```

## Resultados

| | exemplos revisados à mão (32) | gerados (35) |
|---|---|---|
| Acoplamento de controle | 55/55 | 35/35 |
| Cobertura de controle | 51/51 | 35/35 |
| Acoplamento de dados | 50/54 (4 faltas e 7 sobras, todas explicadas) | 21/21 |
| Cobertura de globais | 7/7 | — |

**Estudo de caso, [python-fire](https://github.com/google/python-fire):** 90 pares
de controle e 298 de dados encontrados em 0,4 s. A suíte do fire (14 de 16
arquivos de teste) cobre 56 dos 90 pares de controle (62%).

## Limitações (o que fica de fora de propósito)

- **Métodos de objeto** (`obj.metodo()`): não inferimos o tipo de `obj`.
  No fire: 8 de 65 chamadas entre módulos perdidas.
- **Função guardada em variável / callback** (`f = mod.g; f()`). No fire: 1.
- **Reexportação em `__init__.py`** (`from pkg.core import X`). No fire: 1.
- **Caminhos**: a análise de dados não usa CFG. Pode inventar pares que só
  existem em caminhos inviáveis (sobras previstas) e perder pares que dependem
  do caminho (ex11: 2 faltas).
- **Função interna do mesmo módulo** (`ler()` que devolve `_filtrar()`): o par
  é atribuído a `ler`, não à função interna (ex07: 2 faltas, 2 sobras).
- **Ordem de chamadas entre módulos**: globais podem gerar pares que
  nunca acontecem em execução.
- **Cobertura dinâmica de parâmetro e retorno**: não implementada (trabalho futuro).
- O DynaPyt deixa a execução ~100× mais lenta.

## Referências

**Conceitos**
- Jin, Z.; Offutt, A. J. *Coupling-based criteria for integration testing.*
  Software Testing, Verification and Reliability, 8(3), 1998.
- Wu, S. et al. *Analyzing Data Coupling and Control Coupling in Airborne
  Software.* QRS-C 2025, IEEE, p. 214–221. (O ex10 foi adaptado dele: MC/DC
  em 100% sem cobrir os pares de acoplamento.)
- RTCA. *DO-178C: Software Considerations in Airborne Systems and Equipment
  Certification*, 2011. Seção 6.4.4.d.
- FAA. *CAST-19: Clarification of Structural Coverage Analyses of Data Coupling
  and Control Coupling*, Rev. 2, 2004.
- Chilenski, J. J.; Kurtz, J. L. *Object-Oriented Technology Verification Phase 2
  Handbook — Data Coupling and Control Coupling.* DOT/FAA/AR-07/19, FAA, ago. 2007.

**Ferramentas usadas**
- Eghbali, A.; Pradel, M. *DynaPyt: a dynamic analysis framework for Python.*
  ESEC/FSE 2022. https://github.com/sola-st/DynaPyt
- tree-sitter e tree-sitter-python. https://tree-sitter.github.io
- pytest. https://pytest.org

**Comparação e estudo de caso**
- coverage.py (cobertura de linhas, comparada com o DynaPyt nos ex30 e ex31).
  https://coverage.readthedocs.io
- python-fire (Google), projeto usado no estudo de caso.
  https://github.com/google/python-fire