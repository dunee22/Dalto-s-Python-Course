
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("15- Problemas_graficos\\pedos.csv")

# Creando un grafico lineal
sns.lineplot(x="fecha", y="pedos", data=df)

# Creando un punto en el momento de mas actividad
plt.plot("01-08",16,"o")

# Mostrando el grafico
plt.show()

