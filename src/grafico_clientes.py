from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # sem janela, funciona no Codespaces
import matplotlib.pyplot as plt
import pandas as pd

# raiz do projeto (analise-de-vendas/), independente de onde você roda o script
RAIZ = Path(__file__).resolve().parent.parent
PASTA_GRAFICOS = RAIZ / "graficos"


def gerar_grafico_faturamento(df: pd.DataFrame, top_n: int = 10) -> Path:
    """Salva um PNG com o faturamento total por cliente (top_n maiores)."""
    faturamento = (
        df.groupby("cliente")["valor"]
        .sum()
        .sort_values(ascending=False)
        .head(top_n)
        .sort_values()  # maior fica em cima no gráfico horizontal
    )

    fig, ax = plt.subplots(figsize=(10, 6))
    barras = ax.barh(faturamento.index, faturamento.values, color="#2b6cb0")
    ax.bar_label(barras, labels=[f"R$ {v:,.2f}" for v in faturamento.values], padding=4, fontsize=9)

    ax.set_title(f"Faturamento por cliente (top {top_n})")
    ax.set_xlabel("Faturamento (R$)")
    ax.set_xlim(0, faturamento.max() * 1.18)  # espaço para os rótulos
    ax.spines[["top", "right"]].set_visible(False)

    PASTA_GRAFICOS.mkdir(exist_ok=True)
    caminho = PASTA_GRAFICOS / "faturamento_por_cliente.png"
    fig.tight_layout()
    fig.savefig(caminho, dpi=150)
    plt.close(fig)
    return caminho
