from pathlib import Path

import pandas as pd

CAMINHO_PADRAO = Path(__file__).resolve().parent.parent / "dados" / "vendas.xlsx"


def carregar_vendas(caminho: Path = CAMINHO_PADRAO) -> pd.DataFrame:
    """Lê a planilha de vendas e devolve um DataFrame."""
    if not caminho.exists():
        raise FileNotFoundError(f"Planilha não encontrada: {caminho}")
    return pd.read_excel(caminho)