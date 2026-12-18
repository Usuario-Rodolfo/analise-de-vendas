from analisar_dados import resumo_geral, top_clientes, vendas_por_mes
from carregar_dados import carregar_vendas
from grafico_clientes import gerar_grafico_faturamento
from limpar_dados import limpar_vendas


def main():
    df = limpar_vendas(carregar_vendas())

    resumo = resumo_geral(df)
    print("=== Resumo geral ===")
    print(f"Registros:         {resumo['total_registros']}")
    print(f"Itens vendidos:    {resumo['itens_vendidos']}")
    print(f"Faturamento total: R$ {resumo['faturamento_total']:,.2f}")
    print(f"Ticket médio:      R$ {resumo['ticket_medio']:,.2f}")

    print("\n=== Vendas por mês ===")
    print(vendas_por_mes(df).to_string(index=False))

    print("\n=== Top 5 clientes ===")
    print(top_clientes(df).to_string(index=False))

    caminho = gerar_grafico_faturamento(df)
    print(f"\nGráfico salvo em {caminho}")


if __name__ == "__main__":
    main()
