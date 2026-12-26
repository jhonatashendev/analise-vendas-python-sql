# Análise de Vendas com Python, SQL e Power BI 📊

Projeto de análise de dados de vendas criado do zero para portfólio: uma base de exemplo, análise exploratória em **Python (pandas)**, consultas em **SQL** e as **medidas DAX** equivalentes para montar o mesmo painel no **Power BI**.

> Base fictícia gerada para estudo: 360 pedidos de janeiro a junho de 2026, com produto, categoria, quantidade, preço, região, cidade e canal de venda.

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

## Como rodar a análise em Python

```bash
pip install -r requirements.txt
python src/analise_vendas.py
```

O script lê `dados/vendas.csv`, calcula os KPIs e grava os resumos em `saidas/` (receita por categoria, por região, por mês e ranking de produtos, em CSV).

## Estrutura

```
dados/            Base de vendas de exemplo (CSV)
src/              Script de análise em Python com pandas
sql/              Consultas SQL dos mesmos indicadores
powerbi/          Medidas DAX equivalentes para o painel no Power BI
```

## Tecnologias

- Python (pandas, matplotlib)
- SQL (MySQL / SQL Server)
- Power BI e DAX (medidas em `powerbi/medidas_dax.md`)
- Git e GitHub

---
Projeto de Jhonatas Henrique, Analista de Dados & BI — [github.com/jhonatashendev](https://github.com/jhonatashendev) · [LinkedIn](https://www.linkedin.com/in/jhonatas-henrique-437763315/)
