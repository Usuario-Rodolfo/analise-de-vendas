cat > README.md << 'EOF'
# Análise de Vendas

Projeto em Python que lê uma planilha de vendas, limpa os dados, calcula
indicadores e gera um gráfico de faturamento por cliente.

## O que ele faz

- Carrega `dados/vendas.xlsx` (colunas: data, cliente, vendas, valor)
- Limpa e valida os dados
- Mostra no terminal: resumo geral, vendas por mês e top 5 clientes
- Salva um gráfico de faturamento por cliente em `graficos/`

## Estrutura

    analise-de-vendas/
    ├── dados/          planilha de entrada (vendas.xlsx)
    ├── graficos/       gráficos gerados (PNG)
    ├── src/
    │   ├── main.py             ponto de entrada
    │   ├── carregar_dados.py   leitura da planilha
    │   ├── limpar_dados.py     limpeza e validação
    │   ├── analisar_dados.py   cálculos e indicadores
    │   └── grafico_clientes.py gráfico de faturamento por cliente
    └── requirements.txt

## Como usar

Instale as dependências:

    pip install -r requirements.txt

Coloque a planilha em `dados/vendas.xlsx` e execute, a partir da raiz:

    python src/main.py

O gráfico será salvo em `graficos/faturamento_por_cliente.png`.

## Tecnologias

Python, pandas, openpyxl e matplotlib.
EOF