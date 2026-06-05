import matplotlib
matplotlib.use('Agg')  # evita problemas de ventana en Windows

import matplotlib.pyplot as plt
import pandas as pd

# =========================
# CARGA DE DATOS
# =========================
df = pd.read_csv("walmart_sales.csv")

# =========================
# GRÁFICA 1: Cantidad vendida por categoría
# =========================
plt.figure(figsize=(10,6))

ventas_categoria = df.groupby('category')['quantity'].sum()

plt.bar(ventas_categoria.index, ventas_categoria.values)

plt.title('Cantidad vendida por categoría')
plt.xlabel('Categoría')
plt.ylabel('Unidades vendidas')
plt.xticks(rotation=25)
plt.tight_layout()

plt.savefig('grafica_unidades_vendidas.png')
print("Gráfica 1 guardada: unidades vendidas por categoría")

plt.close()


# =========================
# GRÁFICA 2: Rating promedio por categoría
# =========================
plt.figure(figsize=(10,6))

rating_categoria = df.groupby('category')['rating'].mean()

plt.bar(rating_categoria.index, rating_categoria.values)

plt.title('Rating promedio por categoría')
plt.xlabel('Categoría')
plt.ylabel('Rating promedio')
plt.xticks(rotation=25)
plt.tight_layout()

plt.savefig('grafica_rating_promedio.png')
print("Gráfica 2 guardada: rating promedio por categoría")

plt.close()


# =========================
# GRÁFICA 3: Profit margin por categoría
# =========================
plt.figure(figsize=(10,6))

profit_categoria = df.groupby('category')['profit_margin'].mean()

plt.bar(profit_categoria.index, profit_categoria.values)

plt.title('Margen de ganancia por categoría')
plt.xlabel('Categoría')
plt.ylabel('Profit margin promedio')
plt.xticks(rotation=25)
plt.tight_layout()

plt.savefig('grafica_profit_margin.png')
print("Gráfica 3 guardada: profit margin por categoría")

plt.close()