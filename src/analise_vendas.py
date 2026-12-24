"""Análise de vendas com pandas.

Lê dados/vendas.csv, calcula os principais KPIs e grava resumos em saidas/.
Uso: python src/analise_vendas.py
"""
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent.parent
ARQUIVO = BASE / "dados" / "vendas.csv"
SAIDAS = BASE / "saidas"


def main() -> None:
    df = pd.read_csv(ARQUIVO, parse_dates=["data"])
    df["receita"] = df["quantidade"] * df["preco_unitario"]
    df["ano_mes"] = df["data"].dt.to_period("M").astype(str)

    receita_total = df["receita"].sum()
    pedidos = df["pedido_id"].nunique()
    ticket_medio = receita_total / pedidos

    print("=== KPIs do período ===")
    print(f"Receita total : R$ {receita_total:,.2f}")
    print(f"Pedidos       : {pedidos}")
    print(f"Ticket médio  : R$ {ticket_medio:,.2f}")

    resumos = {
        "receita_por_categoria": df.groupby("categoria")["receita"].sum().sort_values(ascending=False),
        "receita_por_regiao": df.groupby("regiao")["receita"].sum().sort_values(ascending=False),
        "receita_por_canal": df.groupby("canal")["receita"].sum().sort_values(ascending=False),
        "receita_por_mes": df.groupby("ano_mes")["receita"].sum(),
        "top_produtos": df.groupby("produto")["receita"].sum().sort_values(ascending=False).head(10),
    }

    SAIDAS.mkdir(exist_ok=True)
    for nome, serie in resumos.items():
        serie.to_csv(SAIDAS / f"{nome}.csv", header=["receita"])
        print(f"\n--- {nome} ---")
        print(serie.round(2).to_string())


if __name__ == "__main__":
    main()
