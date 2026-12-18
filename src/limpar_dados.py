import pandas as pd

COLUNAS_ESPERADAS = ["data", "cliente", "vendas", "valor"]


def limpar_vendas(df: pd.DataFrame) -> pd.DataFrame:
    """Padroniza tipos e remove linhas inválidas."""
    faltando = [c for c in COLUNAS_ESPERADAS if c not in df.columns]
    if faltando:
        raise ValueError(f"Colunas ausentes na planilha: {faltando}")

    df = df[COLUNAS_ESPERADAS].copy()
    df["data"] = pd.to_datetime(df["data"], errors="coerce")
    df["cliente"] = df["cliente"].astype("string").str.strip()
    df["vendas"] = pd.to_numeric(df["vendas"], errors="coerce")
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")

    df = df.dropna()
    df = df[(df["vendas"] > 0) & (df["valor"] > 0)]
    df = df.drop_duplicates()
    df["vendas"] = df["vendas"].astype(int)
    return df.reset_index(drop=True)