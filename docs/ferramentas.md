# Ferramentas do projeto: o que cada uma faz e como foi usada

Guia das ferramentas e bibliotecas do projeto **analise-vendas-python-sql**, explicando o papel de cada uma e onde ela aparece no código.

## Python

**O que é:** a linguagem de programação em que toda a análise foi escrita.
**Como foi usada:** é a base dos quatro scripts em `src/`. Cada script roda de forma independente pelo terminal (`python src/<script>.py`) e lê a mesma base, `dados/vendas.csv`.

## pandas

**O que é:** a principal biblioteca de análise de dados do Python. Trabalha com tabelas (DataFrames), como uma planilha programável.
**Como foi usada:** em tudo. Lê o CSV, cria a coluna de receita (`quantidade * preco_unitario`), filtra por canal e categoria, agrupa (`groupby`) para os resumos de receita, monta a tabela de contingência do qui-quadrado (`crosstab`) e a classificação da curva ABC. Sem pandas, cada cálculo desses seria feito na mão, linha a linha.

## NumPy

**O que é:** a biblioteca de cálculo numérico do Python, base do pandas e das bibliotecas científicas.
**Como foi usada:** nas contas vetoriais da estatística (médias, percentis), na geração dos números aleatórios com semente fixa da simulação de Monte Carlo e no preparo das variáveis da segmentação (log do ticket).

## matplotlib

**O que é:** a biblioteca clássica de gráficos do Python.
**Como foi usada:** gera todos os gráficos do projeto a partir dos scripts, em SVG (para o README) e em PNG de alta resolução na pasta `imagens/prints/` (os prints usados nas publicações). Nenhum gráfico foi montado manualmente: rodar o script de novo regera todos.

## SciPy

**O que é:** a biblioteca de estatística e matemática científica do Python.
**Como foi usada:** nos testes estatísticos de verdade do projeto: distribuição t do intervalo de confiança, **teste t de Welch** (ticket online x loja física), **teste qui-quadrado** de independência (canal x categoria) e **regressão linear** da previsão de receita (`linregress`).

## scikit-learn

**O que é:** a principal biblioteca de machine learning do Python.
**Como foi usada:** na parte mais avançada do projeto, a **segmentação de pedidos com K-Means** (`src/segmentacao.py`): o algoritmo agrupa os 360 pedidos em 3 perfis (econômico, intermediário e premium) por ticket e quantidade. Antes do agrupamento, o `StandardScaler` coloca as variáveis na mesma escala, para nenhuma dominar o cálculo só por ser maior em número.

## SQL

**O que é:** a linguagem padrão de consulta a bancos de dados.
**Como foi usada:** a pasta `sql/` traz as mesmas perguntas dos KPIs respondidas em SQL (receita total, ticket médio, receita por categoria, região e canal, ranking de produtos). A ideia é mostrar que a pergunta de negócio é a mesma; muda a ferramenta.

## Power BI e DAX

**O que é:** o Power BI é a ferramenta de dashboards da Microsoft; DAX é a linguagem de medidas dele.
**Como foi usada:** a pasta `powerbi/` guarda as medidas DAX equivalentes aos indicadores calculados em Python e SQL, para montar o mesmo painel no Power BI com os mesmos números.

## Git e GitHub

**O que é:** o Git versiona o código (histórico de cada mudança); o GitHub publica o repositório.
**Como foram usados:** cada etapa do projeto entrou como um commit próprio (KPIs, estatística, teste de hipótese, curva ABC, previsão, segmentação), então o histórico do repositório conta a evolução da análise. O GitHub é a vitrine: README com resultados, gráficos e este guia.

## Resumo do fluxo

```
dados/vendas.csv
      |
      v
Python + pandas  ->  KPIs e resumos (src/analise_vendas.py)
      |
      +-> SciPy    ->  estatística, testes e previsão (src/estatisticas.py, src/analises_avancadas.py)
      +-> scikit-learn -> segmentação K-Means (src/segmentacao.py)
      +-> matplotlib -> gráficos SVG e prints PNG (imagens/, imagens/prints/)
      |
      +-> SQL e DAX -> as mesmas perguntas em sql/ e powerbi/
      |
      v
Git + GitHub -> publicação com README e documentação
```
