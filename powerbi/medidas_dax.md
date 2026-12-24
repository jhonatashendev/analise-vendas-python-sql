# Medidas DAX para o painel no Power BI

Modelo: tabela `vendas` importada de `dados/vendas.csv`, com a coluna calculada
`receita = vendas[quantidade] * vendas[preco_unitario]`.

```DAX
Receita Total =
SUM ( vendas[receita] )

Pedidos =
DISTINCTCOUNT ( vendas[pedido_id] )

Ticket Médio =
DIVIDE ( [Receita Total], [Pedidos] )

Quantidade Vendida =
SUM ( vendas[quantidade] )

% Receita da Categoria =
DIVIDE (
    [Receita Total],
    CALCULATE ( [Receita Total], ALL ( vendas[categoria] ) )
)

Receita Mês Anterior =
CALCULATE (
    [Receita Total],
    DATEADD ( vendas[data], -1, MONTH )
)

Variação vs Mês Anterior =
DIVIDE ( [Receita Total] - [Receita Mês Anterior], [Receita Mês Anterior] )
```

Sugestão de página do painel: cartões de Receita Total, Pedidos e Ticket Médio;
barras de receita por categoria e por região; linha de receita por mês;
tabela de top produtos; segmentadores de região, canal e categoria.
