import pandas as pd


def resumo_geral(df: pd.DataFrame) -> dict:
    return {
        "total_registros": len(df),
        "itens_vendidos": int(df["vendas"].sum()),
        "faturamento_total": float(df["valor"].sum()),
        "ticket_medio": float(df["valor"].mean()),
    }


def vendas_por_mes(df: pd.DataFrame) -> pd.DataFrame:
    mes = df["data"].dt.strftime("%Y-%m").rename("mes")
    return df.groupby(mes).agg(itens=("vendas", "sum"), faturamento=("valor", "sum")).reset_index()


def top_clientes(df: pd.DataFrame, n: int = 5) -> pd.DataFrame:
    return (
        df.groupby("cliente")
        .agg(itens=("vendas", "sum"), faturamento=("valor", "sum"))
        .sort_values("faturamento", ascending=False)
        .head(n)
        .reset_index()
    )