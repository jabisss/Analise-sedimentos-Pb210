#%%
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt  # <--- CORREÇÃO 1: Adicionado .pyplot
import seaborn as sns
from scipy.stats import linregress

def limpar_Nan(x,y):
    mascara = ~x.isna() & ~y.isna()
    return x[mascara], y[mascara]

data = pd.read_csv(r"C:\Users\Renat\PycharmProjects\aprendendo-a-aprender\Aprendendo a aparender\data.csv", sep=";")

testemunhos = ["FP1", "FP2", "FP3", "FI1", "FI2"]
dados_limpos = {}

# 3. Loop de Extração e Limpeza
for core in testemunhos:
    x_bruto = data[f"{core} Z (cm)"]
    y_bruto = data[f"{core} Ln Pb-210ex"]

    x_ok, y_ok = limpar_Nan(x_bruto, y_bruto)
    dados_limpos[core] = {"x": x_ok, "y": y_ok}

fig, axes = plt.subplots(len(testemunhos), 1, figsize=(7, 12))

for i, core in enumerate(testemunhos):
    ax = axes[i]

    x = dados_limpos[core]["x"]
    y = dados_limpos[core]["y"]

    res = linregress(x, y)
    r2 = res.rvalue ** 2

    # Plotando os pontos e a reta
    ax.plot(x, y, marker='d', color='black', linestyle='-', markersize=5)
    ax.plot(x, res.intercept + res.slope * x, color='black', linewidth=1.2)

    # Texto da equação
    eq_text = f"y = {res.slope:.2f}x + {res.intercept:.2f}\n$R^2$ = {r2:.4f}"
    ax.text(0.7, 0.9, eq_text, transform=ax.transAxes, fontsize=12, verticalalignment='top')

    # Nome do testemunho no cantinho (como as letras a, b, c da sua imagem)
    ax.text(-0.15, 1.1, f"({core})", transform=ax.transAxes, fontsize=14, fontweight='bold', va='top')

    # Estética
    ax.set_xlabel('Depth (cm)', fontweight='bold', fontsize=11)
    ax.set_ylabel('LN(Pb-210ex)Bq/kg', fontweight='bold', fontsize=11)
    ax.tick_params(axis='both', direction='in', top=False, right=False)

plt.tight_layout()
plt.show()




