
# Leer un archivo CSV con pandas 

import pandas as pd

# Usando la funcion read_csv de pandas, podemos leer un archivo CSV y convertirlo en un DataFrame, que es una estructura de datos tabular muy poderosa.
df = pd.read_csv("13- Archivos\\datos.csv") # Si quisieramos poner encabezados personalizados, podemos usar el parametro "names" y pasarle una lista con los nombres de las columnas. Ejemplo: pd.read_csv("13- Archivos\\datos.csv", names=["Nombre", "Apellido", "Edad"])

#Obteniendo los datos de la columna "Nombre"
nombres = df["Nombre"]


# cadena = "0123456789"
# print(cadena[0:5]) 
# Esto imprime los caracteres desde el indice 0 hasta el indice 4, es decir, "01234", a esto se le llama slicing, y es una forma de obtener una parte de una secuencia (como una cadena, una lista, etc.) usando índices. El primer número es el índice de inicio (inclusive) y el segundo número es el índice de fin (exclusive). Si omites el primer número, se asume que es 0, y si omites el segundo número, se asume que es el final de la secuencia. Por ejemplo, cadena[:5] también imprimiría "01234", y cadena[5:] imprimiría "56789".

# Ordenando el dataframe por la edad
# df_ordenado = df.sort_values("Edad")
# print(df_ordenado)

# Ordenando el dataframe por la edad de forma descendente
df_ordenado_desc = df.sort_values("Edad", ascending=False)
#print(df_ordenado_desc)


# Concatenando dos dataframes
#df_concatenado = pd.concat([df,df2])
#print(df_concatenado)

# Accediendo a las primeras 3 filas con head()
primeras_filas = df.head(3)
#print(primeras_filas)

# Accediendo a las últimas 3 filas con tail()
ultimas_filas = df.tail(3)
print(ultimas_filas)

# Accediendo a las filas y columnas totales con shape
filas_totales, columnas_totales = df.shape
print(f"El dataframe tiene {filas_totales} filas y {columnas_totales} columnas.")

# Obteniendo data estadistica descriptiva con describe()
df_info = df.describe()
print(df_info) 

# Accediendo a un elemento especifico del df con loc
elemento_especifico_loc = df.loc[3, "Nombre"] # Esto accede a la fila con indice 3 y a la columna "Nombre"
print(elemento_especifico_loc)

# Accediendo a un elemento especifico del df con iloc
elemento_especifico_iloc = df.iloc[3,2] # Esto accede a la fila con indice 3 y a la columna con indice 3 (que es la columna "Edad")
print(elemento_especifico_iloc)

# Accediendo a todas las filas de una columna
apellidos = df.iloc[:,1]
print(apellidos)
# Esto funciona de la siguiente forma: el primer ":" indica que queremos todas las filas, y el "1" indica que queremos la columna con indice 1 (que es la columna "Apellido"). Si quisieramos todas las filas de la columna "Edad", podríamos usar df["Edad"] o df.iloc[:,2].

# Accediendo a la fila 3 con loc
fila_3 = df.loc[2,:] # Esto accede a la fila con indice 2 (que es la fila 3, ya que los índices empiezan en 0) y a todas las columnas (indicado por ":")
print(fila_3)

# Accediendo a filas con edad mayor a 30
mayores_30 = df.loc[df["Edad"] > 30,:] 
print(mayores_30)
# Esto funciona de la siguiente forma: df["Edad"] > 30 crea una serie booleana que es True para las filas donde la edad es mayor a 30 y False para las demás. Luego, df.loc[df["Edad"] > 30,:] selecciona solo las filas donde esa condición es True, y todas las columnas (indicado por ":").