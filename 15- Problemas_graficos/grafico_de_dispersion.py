import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("15- Problemas_graficos\\dispersion.csv")

# Creando un grafico de dispersion
sns.scatterplot(x="tiempo", y="dinero", data=df)

# Mostrando el grafico
plt.show()
