# Análise de Vendas com Python, SQL e Power BI 📊

Projeto de análise de dados de vendas criado do zero para portfólio: uma base de exemplo, análise exploratória em **Python (pandas)**, consultas em **SQL** e as **medidas DAX** equivalentes para montar o mesmo painel no **Power BI**.

> Base fictícia gerada para estudo: 360 pedidos de janeiro a junho de 2026, com produto, categoria, quantidade, preço, região, cidade e canal de venda.

## A história por trás da análise

> Cenário fictício, criado para dar contexto à base de exemplo.

A **Horizonte Casa & Tech** é uma loja de médio porte que vende eletrônicos, itens de casa e escritório, esporte, beleza e papelaria, na loja física e no online. No começo de 2026, o dono precisou decidir onde colocar o dinheiro do segundo semestre: abrir uma segunda loja física ou investir de vez no online.

A gerente da loja física jurava que o movimento da loja era o motor das vendas. O responsável pelo online achava o contrário, mas ninguém tinha número: a "análise" era a impressão de quem estava no caixa.

A decisão foi olhar os 360 pedidos do semestre antes de gastar qualquer real. Foi aí que a história mudou:

- O **online respondeu por 65% da receita** (R$ 314.494,00 contra R$ 168.438,00 da loja física), com praticamente o mesmo número de pedidos. A loja física era o motor do movimento, não o da receita.
- O **ticket médio de R$ 1.341,48 escondia a realidade**: metade dos pedidos foi de até R$ 599,50. Quem puxa a média para cima são poucos pedidos grandes de eletrônicos, e 38 pedidos (10,6%) são outliers estatísticos.
- A probabilidade de um pedido online ser de eletrônicos (29,3%) é praticamente igual à dos pedidos em geral (29,2%): **o canal não muda o que o cliente compra**, muda quanto ele gasta.
- Na simulação do mês seguinte, a receita esperada ficou em torno de R$ 80 mil, mas com faixa provável bem larga, de R$ 54,6 mil a R$ 110,6 mil. Planejar só pela média seria planejar no escuro.

Com isso, a decisão fictícia da Horizonte foi investir no online, acompanhar o ticket pela **mediana** (e não só pela média) e usar a faixa da simulação no planejamento, em vez de um número único. Depois, o teste de hipótese da seção de análises avançadas confirmou a intuição com prova estatística: o ticket online é maior de verdade (p = 0,0006).

## Perguntas que o projeto responde

- Qual foi a receita total e o ticket médio do período?
- Quais categorias e produtos geram mais receita?
- Como a receita se distribui por região e por canal (online x loja física)?
- Como a receita evolui mês a mês?

## Resultados da base de exemplo

| Indicador | Valor |
|---|---|
| Receita total | R$ 482.932,00 |
| Pedidos | 360 |
| Ticket médio | R$ 1.341,48 |
| Categoria líder | Eletrônicos (R$ 271.299,60) |
| Produto líder | Notebook (R$ 156.594,60) |
| Região líder | Sudeste (R$ 113.137,70) |
| Melhor mês | 2026-06 (R$ 117.601,50) |

Receita por categoria: Eletrônicos R$ 271.299,60 · Casa e Escritório R$ 130.503,90 · Esporte R$ 55.795,00 · Beleza R$ 21.379,10 · Papelaria R$ 3.954,40.

## Gráficos

![Receita por categoria](imagens/receita_por_categoria.svg)

![Receita por mês](imagens/receita_por_mes.svg)

![Receita por região](imagens/receita_por_regiao.svg)

## Insights da base de exemplo

- **Eletrônicos concentra a receita**: R$ 271.299,60 de R$ 482.932,00 (56%), puxado por Notebook e Monitor. Papelaria é residual (menos de 1%).
- **Online vende quase o dobro da loja física**: R$ 314.494,00 x R$ 168.438,00 (65% da receita), mesmo com os mesmos produtos nos dois canais.
- **Junho foi o melhor mês** (R$ 117.601,50), bem acima da média mensal de cerca de R$ 80 mil, vale investigar o que puxou esse pico antes de tratá-lo como tendência.

## Estatística e probabilidade

Rodando `python src/estatisticas.py`, a base ganha uma camada estatística sobre o ticket por pedido:

| Medida | Valor |
|---|---|
| Média | R$ 1.341,48 |
| Mediana | R$ 599,50 |
| Desvio padrão | R$ 2.202,51 |
| Coeficiente de variação | 164% |
| Intervalo de confiança de 95% da média | R$ 1.113,19 a R$ 1.569,76 |
| Outliers (regra do IQR, acima de R$ 3.449,65) | 38 pedidos (10,6%) |

![Distribuição do ticket por pedido](imagens/histograma_ticket.svg)

O que a estatística revela que os KPIs sozinhos não mostram:

- **A média engana**: a mediana (R$ 599,50) é menos da metade da média (R$ 1.341,48). A distribuição é puxada por poucos pedidos grandes, e o desvio padrão maior que a média (CV de 164%) confirma a dispersão.
- **Probabilidades da base**: 29,2% dos pedidos são de Eletrônicos, 50,3% são online e 32,2% têm ticket acima de R$ 1.000.
- **Canal e categoria são praticamente independentes**: P(Eletrônicos | online) = 29,3% ≈ P(Eletrônicos) = 29,2%. Saber o canal não muda a chance da categoria.
- **Correlação quantidade x receita do pedido: 0,31 (fraca)**. Quem manda no ticket é o preço do produto, não a quantidade comprada.
- **Monte Carlo (10.000 simulações)**: um mês com 60 pedidos tem receita esperada de R$ 80.556,32, faixa provável (P5 a P95) de R$ 54.642,17 a R$ 110.632,44 e 48,5% de chance de passar de R$ 80 mil.

## Análises avançadas

Rodando `python src/analises_avancadas.py`, três análises completam o projeto:

**1. Teste de hipótese: o ticket online é maior de verdade?**
Teste t de Welch comparando o ticket dos dois canais. Online: média de R$ 1.737,54 (181 pedidos). Loja física: média de R$ 940,99 (179 pedidos). Resultado: **t = 3,50 e p = 0,0006**, diferença significativa a 5%. Não é acaso da amostra: o ticket online é maior de verdade.

![Ticket médio por canal](imagens/ticket_por_canal.svg)

**2. Curva ABC (Pareto) dos produtos**
De 14 produtos, só **5 são classe A e respondem por 83,1% da receita**: Notebook, Monitor 24pol, Cadeira de escritório, Mesa de escritório e Tênis de corrida. A classe B tem 5 produtos (13,6%) e a C tem 4 (3,3%). A classificação completa está em `saidas/classificacao_abc.csv`.

![Curva ABC dos produtos](imagens/curva_abc.svg)

**3. Previsão de receita para 2026-07**
Regressão linear sobre a receita mensal de janeiro a junho: tendência de alta de **R$ 8.059,14 por mês** (R² = 0,49). Previsão para julho: **R$ 108.695,65**, com intervalo de previsão de 95% bem largo, de R$ 43.570,38 a R$ 173.820,91. Com só 6 meses de base e um pico em junho, a faixa larga é honesta: a previsão aponta a direção, não um número exato.

![Previsão de receita](imagens/previsao_receita.svg)

## Segmentação de pedidos e independência (machine learning)

Rodando `python src/segmentacao.py`, a parte mais avançada do projeto:

**1. Qui-quadrado: canal e categoria são independentes?**
O teste qui-quadrado sobre a tabela canal x categoria deu **χ² = 3,75 e p = 0,4409**: sem associação. É a confirmação formal do que as probabilidades condicionais já sugeriam: o canal não muda o mix de categorias que o cliente compra.

![Pedidos por canal e categoria](imagens/mapa_canal_categoria.svg)

**2. Segmentação dos pedidos com K-Means (scikit-learn)**
O algoritmo agrupou os 360 pedidos em 3 perfis, por ticket e quantidade:

| Segmento | Pedidos | % dos pedidos | Ticket médio | % da receita |
|---|---|---|---|---|
| Econômico | 129 | 35,8% | R$ 250,70 | 6,7% |
| Intermediário | 121 | 33,6% | R$ 523,81 | 13,1% |
| Premium | 110 | 30,6% | R$ 3.520,09 | 80,2% |

O segmento premium é só 30,6% dos pedidos, mas responde por **80,2% da receita**, o mesmo padrão da curva ABC, agora descoberto pelo algoritmo em vez de uma regra manual. Detalhes em `saidas/perfis_segmentos.csv`.

![Segmentos de pedidos](imagens/segmentos_pedidos.svg)

## Como rodar a análise em Python

```bash
pip install -r requirements.txt
python src/analise_vendas.py
python src/estatisticas.py
python src/analises_avancadas.py
python src/segmentacao.py
```

O primeiro script lê `dados/vendas.csv`, calcula os KPIs e grava os resumos em `saidas/` (receita por categoria, por região, por mês e ranking de produtos, em CSV). O segundo faz a parte estatística e grava `saidas/resumo_estatistico.csv` e `saidas/probabilidades_categoria.csv`. O terceiro roda o teste de hipótese, a curva ABC e a previsão, e grava `saidas/classificacao_abc.csv`. O quarto faz o qui-quadrado e a segmentação, e grava `saidas/perfis_segmentos.csv`. Todos os scripts também salvam os gráficos em PNG de alta resolução em `imagens/prints/`, prontos para apresentações e publicações.

## Estrutura

```
dados/            Base de vendas de exemplo (CSV)
src/              Scripts de análise em Python (KPIs e estatística)
sql/              Consultas SQL dos mesmos indicadores
powerbi/          Medidas DAX equivalentes para o painel no Power BI
```

## Tecnologias

- Python (pandas, matplotlib, scipy, scikit-learn)
- Estatística descritiva, probabilidade e simulação de Monte Carlo
- Machine learning: segmentação de pedidos com K-Means
- Guia de ferramentas do projeto: [docs/ferramentas.md](docs/ferramentas.md) (o que cada uma faz e como foi usada)
- SQL (MySQL / SQL Server)
- Power BI e DAX (medidas em `powerbi/medidas_dax.md`)
- Git e GitHub

---
Projeto de Jhonatas Henrique, Analista de Dados & BI — [github.com/jhonatashendev](https://github.com/jhonatashendev) · [LinkedIn](https://www.linkedin.com/in/jhonatas-henrique-437763315/)
