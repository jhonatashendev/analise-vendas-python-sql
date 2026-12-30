"""Análises avançadas sobre a base de vendas.

Três análises complementares:
1. Teste de hipótese (teste t de Welch): o ticket médio do online é maior
   que o da loja física, ou a diferença pode ser acaso da amostra?
2. Curva ABC (Pareto) dos produtos: classificação A/B/C pela receita.
3. Previsão de receita: regressão linear sobre a receita mensal para
   projetar o mês seguinte, com intervalo de previsão.

Uso: python src/analises_avancadas.py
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
COR = "#2f7d4f"


def teste_hipotese(df: pd.DataFrame) -> dict:
    online = df.loc[df["canal"] == "Online", "receita"]
    loja = df.loc[df["canal"] == "Loja física", "receita"]
    t_stat, p_valor = stats.ttest_ind(online, loja, equal_var=False)

    def ic95(s: pd.Series) -> tuple[float, float]:
        m, se = s.mean(), s.std() / np.sqrt(len(s))
        t = stats.t.ppf(0.975, df=len(s) - 1)
        return m - t * se, m + t * se

    ic_on, ic_loja = ic95(online), ic95(loja)

    print("=== Teste de hipótese: ticket Online x Loja física (teste t de Welch) ===")
    print(f"Online      : n={len(online)}, média R$ {online.mean():,.2f}, mediana R$ {online.median():,.2f}")
    print(f"Loja física : n={len(loja)}, média R$ {loja.mean():,.2f}, mediana R$ {loja.median():,.2f}")
    print(f"t = {t_stat:.2f} | p-valor = {p_valor:.4f}")
    conclusao = (
        "Diferença significativa a 5%: o ticket online é maior de verdade, não é só acaso da amostra."
        if p_valor < 0.05
        else "Sem diferença significativa a 5%: a amostra não prova que o ticket online seja maior."
    )
    print(conclusao)

    medias = [online.mean(), loja.mean()]
    erros = [
        [medias[0] - ic_on[0], medias[1] - ic_loja[0]],
        [ic_on[1] - medias[0], ic_loja[1] - medias[1]],
    ]
    plt.figure()
    plt.bar(["Online", "Loja física"], medias, yerr=erros, capsize=6, color=COR)
    plt.title(f"Ticket médio por canal (IC 95%)\nTeste t de Welch: p = {p_valor:.4f}")
    plt.ylabel("Ticket médio (R$)")
    plt.tight_layout()
    plt.savefig(IMAGENS / "ticket_por_canal.svg")
    plt.savefig(IMAGENS / "prints" / "ticket_por_canal.png", dpi=200)
    plt.close()

    return {
        "media_online": online.mean(),
        "media_loja": loja.mean(),
        "mediana_online": online.median(),
        "mediana_loja": loja.median(),
        "t": t_stat,
        "p": p_valor,
        "conclusao": conclusao,
    }


def curva_abc(df: pd.DataFrame) -> pd.DataFrame:
    abc = (
        df.groupby("produto")["receita"].sum().sort_values(ascending=False).reset_index()
    )
    abc["pct"] = abc["receita"] / abc["receita"].sum() * 100
    abc["pct_acum"] = abc["pct"].cumsum()
    abc["classe"] = np.where(
        abc["pct_acum"] - abc["pct"] < 80, "A", np.where(abc["pct_acum"] - abc["pct"] < 95, "B", "C")
    )

    print("\n=== Curva ABC dos produtos ===")
    print(abc.round(2).to_string(index=False))
    for classe in "ABC":
        parte = abc[abc["classe"] == classe]
        print(f"Classe {classe}: {len(parte)} produtos, {parte['pct'].sum():.1f}% da receita")

    fig, ax1 = plt.subplots()
    ax1.bar(abc["produto"], abc["receita"], color=COR)
    ax1.set_ylabel("Receita (R$)")
    ax1.tick_params(axis="x", rotation=45)
    ax2 = ax1.twinx()
    ax2.plot(abc["produto"], abc["pct_acum"], color="#c0392b", marker="o")
    ax2.axhline(80, color="gray", linestyle="--", linewidth=1)
    ax2.axhline(95, color="gray", linestyle=":", linewidth=1)
    ax2.set_ylabel("% acumulado")
    ax2.set_ylim(0, 110)
    plt.title("Curva ABC (Pareto) dos produtos")
    fig.tight_layout()
    fig.savefig(IMAGENS / "curva_abc.svg")
    fig.savefig(IMAGENS / "prints" / "curva_abc.png", dpi=200)
    plt.close(fig)

    abc.round(2).to_csv(SAIDAS / "classificacao_abc.csv", index=False)
    return abc


def previsao(df: pd.DataFrame) -> dict:
    mensal = df.groupby("ano_mes")["receita"].sum()
    x = np.arange(1, len(mensal) + 1)
    y = mensal.to_numpy()
    reg = stats.linregress(x, y)

    x_prox = len(mensal) + 1
    y_prev = reg.intercept + reg.slope * x_prox
    # Intervalo de previsão de 95%
    y_fit = reg.intercept + reg.slope * x
    s_res = np.sqrt(np.sum((y - y_fit) ** 2) / (len(x) - 2))
    se_prev = s_res * np.sqrt(1 + 1 / len(x) + (x_prox - x.mean()) ** 2 / np.sum((x - x.mean()) ** 2))
    t = stats.t.ppf(0.975, df=len(x) - 2)
    ip_inf, ip_sup = y_prev - t * se_prev, y_prev + t * se_prev

    print("\n=== Previsão de receita (regressão linear sobre a receita mensal) ===")
    print(f"Tendência: R$ {reg.slope:,.2f} por mês (R² = {reg.rvalue ** 2:.2f})")
    print(f"Previsão 2026-07: R$ {y_prev:,.2f}")
    print(f"Intervalo de previsão de 95%: R$ {ip_inf:,.2f} a R$ {ip_sup:,.2f}")

    plt.figure()
    plt.plot(x, y, marker="o", color=COR, label="Receita real")
    plt.plot([1, x_prox], [reg.intercept + reg.slope, y_prev], color="gray", linestyle="--", label="Tendência")
    plt.errorbar([x_prox], [y_prev], yerr=[[y_prev - ip_inf], [ip_sup - y_prev]],
                 fmt="o", color="#c0392b", capsize=6, label="Previsão 2026-07 (IP 95%)")
    plt.xticks(list(x) + [x_prox], list(mensal.index) + ["2026-07"])
    plt.title("Receita mensal e previsão para 2026-07")
    plt.ylabel("Receita (R$)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(IMAGENS / "previsao_receita.svg")
    plt.savefig(IMAGENS / "prints" / "previsao_receita.png", dpi=200)
    plt.close()

    return {"tendencia_mes": reg.slope, "r2": reg.rvalue ** 2,
            "previsao": y_prev, "ip_inf": ip_inf, "ip_sup": ip_sup}


def main() -> None:
    df = pd.read_csv(ARQUIVO, parse_dates=["data"])
    df["receita"] = df["quantidade"] * df["preco_unitario"]
    df["ano_mes"] = df["data"].dt.to_period("M").astype(str)

    SAIDAS.mkdir(exist_ok=True)
    IMAGENS.mkdir(exist_ok=True)
    (IMAGENS / "prints").mkdir(exist_ok=True)
    teste_hipotese(df)
    curva_abc(df)
    previsao(df)
    print("\nArquivos gerados: imagens/ticket_por_canal.svg, imagens/curva_abc.svg, "
          "imagens/previsao_receita.svg, saidas/classificacao_abc.csv")


if __name__ == "__main__":
    main()
