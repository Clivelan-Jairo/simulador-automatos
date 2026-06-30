# Simulador de Automatos Finitos

Projeto Python com interface grafica em Tkinter para simular:

- AFD: Automato Finito Deterministico
- AFN: Automato Finito Nao Deterministico

A interface separa completamente a simulacao de AFD e AFN. O usuario escolhe o tipo no topo da janela antes de carregar os arquivos.

## Estrutura do projeto

```text
simulador-automatos/
|-- main.py
|-- parser.py
|-- interface.py
|-- README.md
|-- requirements.txt
|-- environment.yml
|
|-- modelos/
|   |-- automato.py
|   |-- afd.py
|   `-- afn.py
|
|-- automatos/
|   |-- afd_exemplo.json
|   `-- afn_exemplo.json
|
`-- palavras/
    |-- palavras_afd.txt
    `-- palavras_afn.txt
```

## Interface grafica

A janela principal tem o titulo **Simulador de Automatos Finitos** e oferece:

- Seletor de tipo: `AFD` ou `AFN`
- Botao **Carregar Exemplo**
- Botao **Carregar Automato JSON**
- Botao **Carregar Lista de Palavras**
- Botao **Simular**
- Painel com tipo, arquivo JSON, arquivo TXT, `Q`, `Sigma`, `q0`, `F` e `delta`
- Tabela `Treeview` com as colunas `Palavra` e `Resultado`
- Painel com o caminho percorrido pela palavra selecionada
- Resumo com `Total de palavras`, `Aceitas` e `Rejeitadas`

Ao trocar o tipo selecionado, a interface limpa a definicao formal, os resultados, o caminho e o resumo.

## Separacao por tipo

Para `AFD`, a interface aceita a lista:

```text
palavras/palavras_afd.txt
```

Para `AFN`, a interface aceita a lista:

```text
palavras/palavras_afn.txt
```

Se o usuario selecionar uma lista que nao corresponde ao tipo do automato carregado, a interface exibe um aviso e nao troca a lista atual.

O botao **Carregar Exemplo** carrega automaticamente:

- `AFD`: `automatos/afd_exemplo.json` e `palavras/palavras_afd.txt`
- `AFN`: `automatos/afn_exemplo.json` e `palavras/palavras_afn.txt`

## Arquivos de entrada

Transicao de AFD:

```json
{"origem": "q0", "simbolo": "1", "destino": "q1"}
```

Transicao de AFN:

```json
{"origem": "q0", "simbolo": "a", "destino": ["q0", "q1"]}
```

Use `epsilon` para representar a palavra vazia.

Quando uma palavra contem simbolo fora do alfabeto `Sigma`, ela aparece como `Rejeitada`. Ao selecionar essa palavra na tabela, o painel de caminho mostra uma mensagem indicando o simbolo invalido.

## Como rodar

No terminal, dentro da pasta do projeto:

```bash
python main.py
```

Com Conda:

```bash
conda env create -f environment.yml
conda activate simulador-automatos
python main.py
```

O projeto usa apenas a biblioteca padrao do Python, incluindo `tkinter`.
