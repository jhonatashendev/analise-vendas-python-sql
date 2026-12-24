-- Consultas SQL dos mesmos indicadores da análise em Python.
-- Tabela esperada: vendas (pedido_id, data, produto, categoria, quantidade,
-- preco_unitario, regiao, cidade, canal). Receita = quantidade * preco_unitario.

-- 1) Receita total, pedidos e ticket médio
SELECT
    SUM(quantidade * preco_unitario)              AS receita_total,
    COUNT(DISTINCT pedido_id)                     AS pedidos,
    SUM(quantidade * preco_unitario)
        / COUNT(DISTINCT pedido_id)               AS ticket_medio
FROM vendas;

-- 2) Receita por categoria (maior para menor)
SELECT categoria,
       SUM(quantidade * preco_unitario) AS receita
FROM vendas
GROUP BY categoria
ORDER BY receita DESC;

-- 3) Receita por região
SELECT regiao,
       SUM(quantidade * preco_unitario) AS receita
FROM vendas
GROUP BY regiao
ORDER BY receita DESC;

-- 4) Receita por mês
SELECT SUBSTRING(CAST(data AS CHAR), 1, 7) AS ano_mes,
       SUM(quantidade * preco_unitario)   AS receita
FROM vendas
GROUP BY SUBSTRING(CAST(data AS CHAR), 1, 7)
ORDER BY ano_mes;

-- 5) Top 10 produtos por receita
SELECT produto,
       SUM(quantidade * preco_unitario) AS receita
FROM vendas
GROUP BY produto
ORDER BY receita DESC
LIMIT 10;

-- 6) Receita por canal (online x loja física)
SELECT canal,
       SUM(quantidade * preco_unitario) AS receita
FROM vendas
GROUP BY canal
ORDER BY receita DESC;
