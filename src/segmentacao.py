"""Segmentação de pedidos e teste de independência canal x categoria.

Duas análises avançadas:
1. Teste qui-quadrado de independência entre canal e categoria: confirma
   estatisticamente a observação das probabilidades condicionais.
2. Segmentação dos pedidos com K-Means (scikit-learn): agrupa os pedidos
   em perfis (econômico, intermediário e premium) por ticket e quantidade.

Uso: python src/segmentacao.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

BASE = Path(__file__).resolve().parent.parent
ARQUIVO = BASE / "dados" / "vendas.csv"
SAIDAS = BASE / "saidas"
IMAGENS = BASE / "imagens"
COR = "#2f7d4f"
CORES = ["#2f7d4f", "#e67e22", "#8e44ad"]


def qui_quadrado(df: pd.DataFrame) -> None:
    tabela = pd.crosstab(df["canal"], df["categoria"])
    qui2, p_valor, graus, _ = stats.chi2_contingency(tabela)

    print("=== Qui-quadrado: canal x categoria ===")
    print(tabela.to_string())
    print(f"Qui-quadrado = {qui2:.2f} | graus de liberdade = {graus} | p-valor = {p_valor:.4f}")
    print(
        "Conclusão: canal e categoria são independentes (p alto), o canal não "
        "muda o mix de categorias."
        if p_valor >= 0.05
        else "Conclusão: há associação entre canal e categoria (p < 0,05)."
    )

    fig, ax = plt.subplots()
    imagem = ax.imshow(tabela.to_numpy(), cmap="Greens")
    ax.set_xticks(range(len(tabela.columns)), tabela.columns, rotation=30, ha="left")
    ax.set_yticks(range(len(tabela.index)), tabela.index)
    for i in range(tabela.shape[0]):
        for j in range(tabela.shape[1]):
            ax.text(j, i, tabela.iloc[i, j], ha="center", va="center", fontsize=11)
    ax.set_title(f"Pedidos por canal x categoria (qui-quadrado: p = {p_valor:.4f})")
    fig.colorbar(imagem, ax=ax, label="Pedidos")
    fig.tight_layout()
    fig.savefig(IMAGENS / "mapa_canal_categoria.svg")
    fig.savefig(IMAGENS / "prints" / "mapa_canal_categoria.png", dpi=200)
    plt.close(fig)


def segmentacao(df: pd.DataFrame) -> pd.DataFrame:
    caracteristicas = df[["receita", "quantidade"]].copy()
    caracteristicas["receita_log"] = np.log1p(df["receita"])
    X = StandardScaler().fit_transform(caracteristicas[["receita_log", "quantidade"]])

    modelo = KMeans(n_clusters=3, n_init=10, random_state=42)
    df["segmento_id"] = modelo.fit_predict(X)

    perfis = (
        df.groupby("segmento_id")
        .agg(pedidos=("receita", "size"), ticket_medio=("receita", "mean"),
             ticket_mediano=("receita", "median"), quantidade_media=("quantidade", "mean"),
             receita_total=("receita", "sum"))
        .sort_values("ticket_medio")
    )
    nomes = ["Econômico", "Intermediário", "Premium"]
    perfis["segmento"] = nomes
    mapa = dict(zip(perfis.index, nomes))
    df["segmento"] = df["segmento_id"].map(mapa)
    perfis["pct_pedidos"] = perfis["pedidos"] / len(df) * 100
    perfis["pct_receita"] = perfis["receita_total"] / df["receita"].sum() * 100

    print("\n=== Segmentação dos pedidos (K-Means, 3 perfis) ===")
    print(perfis.round(2).to_string())

    fig, ax = plt.subplots()
    for nome, cor in zip(nomes, CORES):
        parte = df[df["segmento"] == nome]
        ax.scatter(parte["quantidade"], parte["receita"], label=nome, alpha=0.65, color=cor)
    ax.set_yscale("log")
    ax.set_xlabel("Quantidade por pedido")
    ax.set_ylabel("Ticket do pedido (R$, escala log)")
    ax.set_title("Segmentos de pedidos: quantidade x ticket")
    ax.legend()
    fig.tight_layout()
    fig.savefig(IMAGENS / "segmentos_pedidos.svg")
    fig.savefig(IMAGENS / "prints" / "segmentos_pedidos.png", dpi=200)
    plt.close(fig)

    saida = perfis.reset_index(drop=True)[
        ["segmento", "pedidos", "pct_pedidos", "ticket_medio", "ticket_mediano",
         "quantidade_media", "receita_total", "pct_receita"]
    ]
    saida.round(2).to_csv(SAIDAS / "perfis_segmentos.csv", index=False)
    return saida


def main() -> None:
    df = pd.read_csv(ARQUIVO, parse_dates=["data"])
    df["receita"] = df["quantidade"] * df["preco_unitario"]
    SAIDAS.mkdir(exist_ok=True)
    (IMAGENS / "prints").mkdir(parents=True, exist_ok=True)
    qui_quadrado(df)
    segmentacao(df)
    print("\nArquivos gerados: imagens/mapa_canal_categoria.svg, "
          "imagens/segmentos_pedidos.svg, prints em imagens/prints/, "
          "saidas/perfis_segmentos.csv")


if __name__ == "__main__":
    main()
