# Acoplamento de controle e de dados entre módulos Python

**Universidade Federal de Pernambuco**  
**Centro de Informática**  
**Disciplina:** IN1080-2026.2 - Análise de Programas  
**Professor:** Leopoldo Teixeira  
**Aluna:** Aline Franciele Correia da Silva - afcs@cin.ufpe.br

Esta ferramenta identifica os **acoplamentos entre módulos** de um programa Python
e mede **quais deles são exercitados pelos testes**, conforme o objetivo 6.4.4.d
da DO-178C (cobertura de acoplamento de controle e de dados).

## Apresentação

- [Slides da apresentação final (PDF)](documentos/Acoplamento%20entre%20m%C3%B3dulos%20Python_apresenta%C3%A7%C3%A3o%20final.pdf)
- [Protótipo interativo do plugin (ex10)](https://alinefccorreia.github.io/IN1080-analise-de-programas/documentos/plugin_ex10.html): mostra no código os acoplamentos encontrados e quais os testes cobriram

## Funcionalidades

| Análise | Definição | Técnica |
|---|---|---|
| **Acoplamento de controle** | Um módulo invoca uma função definida em outro módulo. | Análise estática (tree-sitter) |
| **Acoplamento de dados** | Um valor definido em um módulo é utilizado em outro, por meio de **parâmetro**, **valor de retorno** ou **variável global** (pares definição-uso, conforme Jin & Offutt). | Análise estática (tree-sitter) |
| **Cobertura** | Identificação dos pares exercitados durante a execução da suíte de testes. | Análise dinâmica (DynaPyt) |

### Exemplo de saída (acoplamento de controle)
```
controle.ciclo:L12 -> sensores.ler
```
Na linha 12 de `controle.py`, dentro da função `ciclo`, há uma chamada à
função `ler` de `sensores.py`.

### Exemplo de saída (acoplamento de dados)
```
parametro pressao_total  controle.ciclo:L15 -> velocidade.calcular:L3
retorno   calcular       velocidade.calcular:L5 -> controle.ciclo:L16
```
O parâmetro `pressao_total` é definido em `controle.py` e passado na chamada
da linha 15; seu primeiro uso em `velocidade.calcular` ocorre na linha 3.
O valor retornado na linha 5 de `velocidade.py` é usado na linha 16 de
`controle.py`.

## Instalação

Requer Python 3.13 (testado no Windows 11).

```
python -m venv .venv
.venv\Scripts\activate          # Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
```

Opcional: o [Graphviz](https://graphviz.org/download/) (comando `dot` no PATH), usado
apenas pelo `diagram_graphviz.py`. O resto da ferramenta não precisa dele.

## Como rodar

Todos os comandos são executados a partir da raiz do repositório.

### Avaliação completa
Compara a ferramenta com os gabaritos dos exemplos (controle, cobertura de
controle, dados e cobertura de globais):
```
python analisador/evaluate.py
```
Como executa cada exemplo sob o DynaPyt, leva cerca de 3 minutos.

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
Cada execução tem limite de 600 s (projetos grandes: ver Estudo de caso).

### Cobertura de globais
```
python analisador/data_coverage.py              # as duas pastas de exemplos
python analisador/data_coverage.py <pasta>      # um exemplo, um projeto ou uma pasta de exemplos
```

### Estudo de caso (projeto real)
```
python analisador/case_study.py <pasta> [--cobertura controle|globais|completo] [--paralelo N] [--timeout S]
```
- `controle` (padrão): análise estática e cobertura de controle;
- `globais`: mede só as globais e completa um resultado de controle já salvo;
- `completo`: os dois, em sequência (a suíte roda duas vezes).

Cada arquivo de teste roda num processo separado, `--paralelo` por vez, com
limite de `--timeout` segundos (padrão 7200). O resultado fica em
`resultados/<pasta>.json`.

### Rodar em outro projeto

1. Instale no `.venv` as dependências do projeto (senão os testes falham na importação).
2. Passe uma pasta que contenha só o pacote do projeto (o código e os testes), sem
   `setup.py`, `docs/`, `examples/` etc., porque todo `.py` da pasta é tratado como
   módulo. No fire, a pasta usada foi `..\estudo_fire`, com uma cópia só de `fire/`.
3. Comece pela análise estática, que não executa nada e leva segundos:
   ```
   python analisador/control_coupling.py <pasta>
   python analisador/data_coupling.py <pasta>
   ```
4. Depois rode a cobertura com `case_study.py`. Sob o DynaPyt a suíte fica bem mais
   lenta (no fire, 2h40 para controle e 6h40 para globais, com 6 processos); em
   projetos grandes, aumente `--timeout` e use `--paralelo`.

### Diagramas
```
python analisador/diagram.py resultados/<pasta>.json
python analisador/diagram_graphviz.py resultados/<pasta>.json --agrupar <pacote>
```
O primeiro gera `<pasta>_controle.md` e `<pasta>_dados.md` (Mermaid): cada seta liga dois
módulos e tem a cor da cobertura (verde: tudo coberto; amarelo: parte; vermelho: nada).
O segundo gera `<pasta>_controle.pdf` com o Graphviz (precisa do comando `dot`), com as
mesmas cores, e junta num nó só os módulos do pacote indicado em `--agrupar`, como
`fire.console` na Figura 4 do relatório.

### Como reproduzir o estudo de caso do fire
```
git clone https://github.com/google/python-fire ..\python-fire
git -C ..\python-fire checkout 716bbc2
mkdir ..\estudo_fire; Copy-Item -Recurse ..\python-fire\fire ..\estudo_fire\fire
Remove-Item ..\estudo_fire\fire\*fuzz_test.py
python analisador/case_study.py ..\estudo_fire --paralelo 6 --timeout 21600
python analisador/case_study.py ..\estudo_fire --paralelo 6 --timeout 21600 --cobertura globais
```
Os dois testes de fuzz foram removidos: eles exercitam só `docstrings.parse` e
`parser.DefaultParseValue`, e `docstrings` e `parser` não chamam nem leem globais de
outros módulos do fire, então a exclusão não muda a cobertura. (Eles também dependem
dos pacotes hypothesis e Levenshtein, não instalados.)
A suíte completa levou cerca de 2h40 com 6 processos em paralelo na cobertura de
controle, e cerca de 6h40 na de globais.

### Gerar os exemplos combinados
```
python gerar_combinacoes.py      # apaga e recria exemplos_gerados/
```

## Formato do gabarito

Cada exemplo fica em uma pasta própria, com os módulos Python e um
`gabarito.json` que descreve o resultado esperado. Exemplo (ex02, resumido):

```json
{
  "exemplo": "ex02_dados_parametro",
  "descricao": "Parâmetro (só o primeiro uso) e retorno; R1 inalcançável",
  "entrada": "controle.ciclo",
  "suite": ["ciclo()"],
  "controle": [
    {
        "id": "C1", 
        "de": "controle.ciclo:L15", 
        "para": "velocidade.calcular",
        "coberto": true, 
        "escopo": "dentro"}
  ],
  "dados": [
    {
        "id": "P1", "tipo": "parametro", "var": "pressao_total",
        "def": "controle.ciclo:L15", "uso": "velocidade.calcular:L3",
         "coberto": true, "escopo": "dentro"}
  ],
  "nao_esperados": [
    {  
        "categoria": "inviavel",
        "motivo": "120.0 < 101.3 é sempre falso; R1 inalcançável a partir da entrada",
        "tipo": "retorno", "var": "calcular",
        "def": "velocidade.calcular:L4", 
        "uso": "controle.ciclo:L16"}
  ]
}
```

| Campo | Significado |
|---|---|
| `entrada` | Função a partir da qual o exemplo é executado. |
| `suite` | Chamadas executadas pela análise dinâmica quando o exemplo não tem testes pytest. |
| `controle` | Pares de controle esperados: `de` (módulo.função:linha da chamada) e `para` (função chamada). |
| `dados` | Pares de dados esperados: `tipo` (`parametro`, `retorno` ou `global`), `var`, `def` (onde o valor é definido) e `uso` (onde é usado). |
| `coberto` | Indica se a suíte do exemplo exercita o par. |
| `escopo` | `dentro`: a ferramenta deve encontrar o par. `fora`: o par existe, mas está fora do escopo declarado (ex.: métodos de objeto) e não é contado como erro. |
| `nao_esperados` | Pares que uma análise poderia relatar, mas que **não** são acoplamentos esperados. Cada um tem uma `categoria` e um `motivo`. |

### Categorias de `nao_esperados`

| Categoria | Significado |
|---|---|
| `erro` | Par que nenhuma análise correta deve relatar (ex.: chamada interna ao mesmo módulo, em ex07 e ex13; acoplamento transitivo, em ex08). |
| `ingenuo` | Par que uma análise ingênua relataria, mas que o critério exclui. Ex.: em ex02, `pressao_total` é usado nas linhas 3 e 5 de `velocidade.calcular`; só o primeiro uso (L3) forma par. |
| `inviavel` | Par cujo caminho nunca é executado. Uma análise que não considera caminhos o relata. Ex.: em ex02, a condição `120.0 < 101.3` é sempre falsa, então o retorno da linha 4 nunca ocorre. |
| `sem_ordem` | Par de global que não ocorre, porque outra escrita sempre substitui o valor antes da leitura. Uma análise que não considera a ordem o relata (ex05 e ex06). |
| `interna_opaca` | Par relatado por uma análise que trata funções internas do módulo como caixa-preta: a definição fica na linha da chamada interna, e não onde o valor é produzido (ex07: `sensores.ler:L8` em vez de `sensores._filtrar:L3`). |

## Como ler a avaliação

O `evaluate.py` compara o que a ferramenta encontra com o gabarito:

- **faltou** (falso negativo): par esperado que a ferramenta não encontrou;
- **sobrou** (falso positivo): par encontrado que o gabarito não esperava;
- **sobra prevista**: sobra que consta em `nao_esperados`. A saída mostra a
  categoria, por exemplo `(previsto: inviavel)`. Trata-se de uma limitação
  conhecida e declarada, não de um erro inesperado.

Pares com `escopo: fora` não entram nessas contas e são informados à parte
("Fora do escopo de controle: 0 de 7 encontrados").

## Estrutura

```
analisador/
  case_study.py         estudo de caso num projeto real (um processo por arquivo de teste)
  control_coupling.py   acoplamento de controle (estático)
  data_coupling.py      acoplamento de dados: parâmetro, retorno, global (estático)
  dynamic_calls.py      análise DynaPyt: registra as chamadas que aconteceram
  dynamic_globals.py    análise DynaPyt: registra escritas/leituras de globais
  instrumentation.py    copia, instrumenta e executa com DynaPyt
  control_coverage.py   cobertura de controle (estático × dinâmico)
  data_coverage.py      cobertura de globais
  diagram.py            diagramas Mermaid de acoplamento e cobertura entre módulos
  diagram_graphviz.py   diagrama de controle em PDF (Graphviz), com agrupamento de pacotes
  evaluate.py           compara tudo com os gabaritos
  utils.py
documentos/             apresentações de acompanhamento e final (PDF) e protótipo do plugin (HTML)
exemplos_acoplamento/   32 exemplos revisados à mão, cada um com gabarito.json
exemplos_gerados/       35 exemplos gerados (7 formas de import × 5 lugares da chamada)
exemplos_limitacoes/    4 programas fora do oráculo: dado em coleção, em atributo, por alias e atribuição composta
resultados/             saídas do estudo de caso (JSON e diagramas)
exemplo_pytest/         exemplo com suíte pytest
exemplo_ex10_pytest/    ex10 (adaptado de Wu et al.) com testes pytest: 100% de controle, 2/6 de globais            
```

## Resultados

| | exemplos revisados à mão (32) | gerados (35) |
|---|---|---|
| Acoplamento de controle | 55/55 | 35/35 |
| Cobertura de controle | 51/51 | 35/35 |
| Acoplamento de dados | 50/54 (4 faltas e 7 sobras, todas explicadas) | 21/21 |
| Cobertura de globais | 7/7 | — |

A tabela mede se a ferramenta acerta (comparando com o gabarito), não a
cobertura dos testes. A cobertura em si é menor: 51 de 55 pares de controle
e 7 de 15 de globais, porque alguns exemplos têm de propósito pares que os
testes não executam.

**Estudo de caso, [python-fire](https://github.com/google/python-fire)** (19 arquivos
de teste, 6 processos em paralelo):

| | encontrados (estático, 0,4 s) | cobertos pela suíte | tempo sob DynaPyt |
|---|---|---|---|
| Acoplamento de controle | 90 | 67 (74%) | cerca de 2h40 |
| Acoplamento de dados | 298 (112 parâmetro, 175 retorno, 11 global) | globais: 7 de 11 (limite inferior) | cerca de 6h40 |

![Acoplamentos de controle do python-fire coloridos pela cobertura](resultados/estudo_fire_controle.png)

Verde: todos os pares cobertos; amarelo: parte; vermelho: nenhum. Os 9 módulos de
`fire.console` aparecem agrupados (nenhum dos 19 pares internos é exercitado).

Os pares de controle não cobertos estão quase todos em `fire.console`. Parâmetro e
retorno não têm cobertura dinâmica.

A cobertura de globais (`--cobertura globais`) cobre 7 dos 11 pares de globais.
Três arquivos de teste (`core_test`, `fire_test` e `helptext_test`) passaram do
limite de 6 h nessa medição, embora tenham terminado na de controle (cerca de
2h30, 2h10 e 1h20), provavelmente porque registrar cada leitura e escrita custa
mais. Os eventos de um arquivo que não termina são descartados, então 7/11 é um limite inferior.
Os 4 pares não cobertos estão em módulos testados por esses arquivos:

- `decorators.ACCEPTS_POSITIONAL_ARGS` lida em `helptext` (L197, L337 e L709);
- `trace.CALLED_CALLABLE` lida em `core._CallAndUpdateTrace:L697`, no ramo de
  objetos chamáveis que não são classes nem funções.

Arquivos do estudo de caso:
- [`resultados/estudo_fire.json`](resultados/estudo_fire.json): pares de controle e de
  dados encontrados pela análise estática, pares de controle e de globais cobertos,
  chamadas que ocorreram na execução e a análise estática não achou, e o tempo de cada
  arquivo de teste;
- [`resultados/estudo_fire_controle.md`](resultados/estudo_fire_controle.md) e
  [`resultados/estudo_fire_dados.md`](resultados/estudo_fire_dados.md): diagramas de
  controle e de dados, coloridos pela cobertura;
- [`resultados/estudo_fire_amostra.md`](resultados/estudo_fire_amostra.md): os 25 pares
  de dados sorteados e conferidos à mão, com o veredito e a causa de cada um.

O ex10 com pytest está em [`resultados/exemplo_ex10_pytest.json`](resultados/exemplo_ex10_pytest.json),
com os diagramas [`_controle.md`](resultados/exemplo_ex10_pytest_controle.md) e
[`_dados.md`](resultados/exemplo_ex10_pytest_dados.md).

## Limitações (o que fica de fora)

- **Métodos de objeto** (`obj.metodo()`): não inferimos o tipo de `obj`.
  No fire: 20 das 22 chamadas entre módulos perdidas (métodos de `FireTrace` e `FireTraceElement`).
- **Função guardada em variável / callback** (`f = mod.g; f()`). No fire: 1.
- **Reexportação em `__init__.py`** (`from pkg.core import X`). No fire: 1.
- **Reflexão**: o fire chama funções do usuário por nome, em tempo de execução
  (95 chamadas para os componentes dos testes). Isso não é acoplamento entre
  módulos da biblioteca e fica fora da contagem acima. No oráculo, o `getattr` do ex09 é um falso negativo (fora do escopo).
- **Caminhos e chamadas internas**: a análise de dados não usa CFG nem é
  interprocedural (trabalho futuro). Pode inventar pares que só
  existem em caminhos inviáveis (sobras previstas) e perder pares que dependem
  do caminho (ex11: 2 faltas).
- **Função interna do mesmo módulo** (`ler()` que devolve `_filtrar()`): o par
  é atribuído a `ler`, não à função interna (ex07: 2 faltas, 2 sobras).
- **Ordem de chamadas entre módulos**: globais podem gerar pares que
  nunca acontecem em execução.
- **Definição por `for`, compreensão ou chamada em várias linhas**: só atribuições
  simples e parâmetros contam como definição (fire: 4 de 7 pares de parâmetro
  conferidos com a linha da definição errada).
- **Escrita tomada como uso**: o primeiro uso é procurado pelo nome da variável,
  sem distinguir leitura de escrita (fire: R4, junto com a falta de CFG).
- **Aliasing e dados em atributos ou coleções** (`estado["p"] = x`, `obj.p = x`,
  `lista = mod.l; lista.append(x)`): a análise vê a variável global, mas não o que
  muda dentro dela. Nos 3 programas de aliasing de `exemplos_limitacoes/` (`colecao`, `atributo` e `alias`), o par real não é identificado, e a leitura é ligada à linha que criou o objeto. Para ver:
  `python analisador/data_coupling.py exemplos_limitacoes/colecao`.
- **Atribuição composta** (`x += 1`): não é tratada como escrita. Num exemplo em C
  fornecido pelo orientador, traduzido para Python, a global é incrementada com `+=`
  antes de ser lida; a ferramenta perde esse par e liga a leitura à inicialização (`x = 0`).
  Para ver: `python analisador/data_coupling.py exemplos_limitacoes/atribuicao_composta`.
- **Cobertura dinâmica de parâmetro e retorno**: não implementada (trabalho futuro).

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