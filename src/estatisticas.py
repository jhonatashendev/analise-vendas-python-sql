"""Estatística e probabilidade aplicadas à base de vendas.

Complementa analise_vendas.py: estatística descritiva do ticket por pedido,
intervalo de confiança da média, detecção de outliers (regra do IQR),
probabilidades empíricas e condicionais, correlação e uma simulação de
Monte Carlo da receita mensal. Também gera o histograma do ticket.

Uso: python src/estatisticas.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

BASE = Path(__file__).resolve().parent.parent
ARQUIVO = BASE / "dados" / "vendas.csv"
SAIDAS = BASE / "saidas"
IMAGENS = BASE / "imagens"


def main() -> None:
    df = pd.read_csv(ARQUIVO, parse_dates=["data"])
    df["receita"] = df["quantidade"] * df["preco_unitario"]
    ticket = df["receita"]

    # --- Estatística descritiva do ticket ---
    q1, mediana, q3 = ticket.quantile([0.25, 0.5, 0.75])
    iqr = q3 - q1
    limite_sup = q3 + 1.5 * iqr
    limite_inf = q1 - 1.5 * iqr
    outliers = ticket[(ticket > limite_sup) | (ticket < limite_inf)]
    media = ticket.mean()
    desvio = ticket.std()
    cv = desvio / media * 100

    resumo = pd.Series(
        {
            "pedidos": len(ticket),
            "media": media,
            "mediana": mediana,
            "desvio_padrao": desvio,
            "coef_variacao_pct": cv,
            "minimo": ticket.min(),
            "q1": q1,
            "q3": q3,
            "maximo": ticket.max(),
            "iqr": iqr,
            "limite_superior_outlier": limite_sup,
            "outliers_qtd": len(outliers),
            "outliers_pct": len(outliers) / len(ticket) * 100,
        }
    )

    print("=== Estatística descritiva do ticket (R$) ===")
    print(resumo.round(2).to_string())

    # --- Intervalo de confiança de 95% para o ticket médio (distribuição t) ---
    n = len(ticket)
    erro_padrao = desvio / np.sqrt(n)
    t_crit = stats.t.ppf(0.975, df=n - 1)
    ic_inf, ic_sup = media - t_crit * erro_padrao, media + t_crit * erro_padrao
    print(f"\nIC 95% do ticket médio: R$ {ic_inf:,.2f} a R$ {ic_sup:,.2f}")

    # --- Probabilidades empíricas e condicionais ---
    prob_categoria = df["categoria"].value_counts(normalize=True).sort_values(ascending=False) * 100
    p_online = (df["canal"] == "Online").mean() * 100
    p_ticket_alto = (ticket > 1000).mean() * 100
    p_eletro = (df["categoria"] == "Eletrônicos").mean() * 100
    p_eletro_dado_online = (
        (df.loc[df["canal"] == "Online", "categoria"] == "Eletrônicos").mean() * 100
    )
    p_online_dado_eletro = (
        (df.loc[df["categoria"] == "Eletrônicos", "canal"] == "Online").mean() * 100
    )

    print("\n=== Probabilidade de um pedido ser de cada categoria (%) ===")
    print(prob_categoria.round(1).to_string())
    print(f"\nP(pedido online)                 : {p_online:.1f}%")
    print(f"P(ticket acima de R$ 1.000)      : {p_ticket_alto:.1f}%")
    print(f"P(Eletrônicos)                   : {p_eletro:.1f}%")
    print(f"P(Eletrônicos | online)          : {p_eletro_dado_online:.1f}%")
    print(f"P(online | Eletrônicos)          : {p_online_dado_eletro:.1f}%")

    # --- Correlação entre quantidade e receita do pedido ---
    corr = df["quantidade"].corr(df["receita"])
    print(f"\nCorrelação quantidade x receita do pedido: {corr:.2f}")

    # --- Monte Carlo: receita de um mês com 60 pedidos (bootstrap da base) ---
    rng = np.random.default_rng(42)
    simulacoes = rng.choice(ticket.to_numpy(), size=(10_000, 60), replace=True).sum(axis=1)
    mc_media = simulacoes.mean()
    mc_p5, mc_p95 = np.percentile(simulacoes, [5, 95])
    p_acima_80k = (simulacoes > 80_000).mean() * 100
    print("\n=== Monte Carlo: mês com 60 pedidos (10.000 simulações) ===")
    print(f"Receita esperada : R$ {mc_media:,.2f}")
    print(f"Faixa provável (P5 a P95): R$ {mc_p5:,.2f} a R$ {mc_p95:,.2f}")
    print(f"P(receita acima de R$ 80 mil): {p_acima_80k:.1f}%")

    # --- Histograma do ticket ---
    IMAGENS.mkdir(exist_ok=True)
    ticket.plot(kind="hist", bins=20, color="#2f7d4f", title="Distribuição do ticket por pedido (R$)")
    plt.tight_layout()
    (IMAGENS / "prints").mkdir(exist_ok=True)
    plt.savefig(IMAGENS / "histograma_ticket.svg")
    plt.savefig(IMAGENS / "prints" / "histograma_ticket.png", dpi=200)
    plt.close()

    # --- Saídas em CSV ---
    SAIDAS.mkdir(exist_ok=True)
    resumo.round(2).to_csv(SAIDAS / "resumo_estatistico.csv", header=["valor"])
    prob_categoria.round(1).to_csv(SAIDAS / "probabilidades_categoria.csv", header=["probabilidade_pct"])
    print("\nArquivos gerados: imagens/histograma_ticket.svg, "
          "saidas/resumo_estatistico.csv, saidas/probabilidades_categoria.csv")


if __name__ == "__main__":
    main()
