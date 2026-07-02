import pandas as pd
from tabulate import tabulate
import locale
import matplotlib.pyplot as plt

# Carregar dados do Excel
df = pd.read_excel("dados.xlsx")

# Mostrar nomes das colunas e primeiras linhas (verificação)
print(df.columns)
print(df.head())

# Calcular receitas, despesas e saldo
receitas = df[df["CATEGORIA"] == "RECEITA"]["VALOR"].sum()
despesas = df[df["CATEGORIA"] == "DESPESA"]["VALOR"].sum()
saldo = receitas - despesas

# Formatar valores em moeda brasileira
locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
receitas_fmt = locale.currency(receitas, grouping=True)
despesas_fmt = locale.currency(despesas, grouping=True)
saldo_fmt = locale.currency(saldo, grouping=True)

# Criar relatório
relatorio = f"""
RELATÓRIO FINANCEIRO
--------------------
Total de Receitas: {receitas_fmt}
Total de Despesas: {despesas_fmt}
Saldo Final: {saldo_fmt}
"""

# Salvar relatório em arquivo
with open("relatorio.txt", "w") as f:
    f.write(relatorio)

# Mostrar tabela e relatório no terminal
print(tabulate(df, headers="keys", tablefmt="grid"))
print(relatorio)

# Criar gráfico de barras
plt.bar(["Receitas", "Despesas", "Saldo"], [receitas, despesas, saldo], color=["green", "red", "blue"])
plt.title("Resumo Financeiro")
plt.ylabel("Valor (R$)")
plt.savefig("grafico.png")
plt.show()

