import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("15- Problemas_graficos\\bigotes.csv")

# Creando un grafico de bigotes
sns.boxplot(x="categoria", y="valor", data=df, palette="bright")

# Mostrando el grafico
plt.show()
