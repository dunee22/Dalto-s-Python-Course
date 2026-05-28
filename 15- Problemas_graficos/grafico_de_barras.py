
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("15- Problemas_graficos\\cofla_ingresos.csv")

# Creando un grafico de barras
sns.barplot(x="fuente", y="ingreso", data=df,palette="bright")

# Obteniendo el total de ingresos
total_ingresos = df["ingreso"].sum()

# Mostrando el total de ingresos
print(f"Total de ingresos: ${total_ingresos} USD")

# Mostrando el grafico
plt.show()

