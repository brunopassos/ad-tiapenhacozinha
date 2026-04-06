import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('vendas_tiapenha.csv')
df['Faturamento'] = df['Quantidade'] * df['Preco_Unitario']
resumo = df.groupby('Produto')['Faturamento'].sum().sort_values(ascending=False)

resumo.plot(kind='bar', color='pink', title='Vendas Tia Penha')
plt.tight_layout()
plt.savefig('evidencia_tiapenha.png')
print("Gráfico Gerado!")