
# Cambiar el tipo de dato de una columna

import pandas as pd

df= pd.read_csv("14- Problemas_archivos_resueltos\\datos.csv")

df["Edad"] = df["Edad"].astype(str) 
# Esto convierte la columna "Edad" a tipo entero. Si la columna contiene valores que no se pueden convertir a enteros, se generará un error. En ese caso, podrías usar pd.to_numeric(df["Edad"], errors='coerce') para convertir los valores no convertibles a NaN (Not a Number) en lugar de generar un error.

# Mostrar el tipo de dato del primer elemento de la columna "Edad" para verificar que se ha cambiado a string
print(type(df["Edad"][0])) 
# Esto accede al primer elemento de la columna "Edad" usando df["Edad"][0] y luego imprime su tipo de dato usando type(). Debería mostrar <class 'str'> si la conversión se ha realizado correctamente.

# Remplazando los datos Alex por Alejandro
df["Nombre"] = df["Nombre"].replace("Alex", "Alejandro")
# Esto reemplaza todas las ocurrencias de "Alex" por "Alejandro" en la columna "nombre". El método replace() toma el valor a buscar (en este caso, "Alex") y el valor de reemplazo (en este caso, "Alejandro") y devuelve una nueva serie con los valores reemplazados. Luego, asignamos esta nueva serie de vuelta a la columna "nombre" para actualizar los datos en el DataFrame.

# Mostrando la columna nombre para verificar que se ha reemplazado "Alex" por "Alejandro"
print(df["Nombre"]) 
# Esto imprime la columna "nombre" del DataFrame para verificar que se ha reemplazado "Alex" por "Alejandro". Deberías ver que todas las ocurrencias de "Alex" han sido reemplazadas por "Alejandro" en la salida.


# Eliminando filas con datos faltantes
df = df.dropna() 
# Esto elimina todas las filas que contienen al menos un valor faltante (NaN) en el DataFrame. El método dropna() devuelve un nuevo DataFrame sin las filas con valores faltantes, y al asignarlo de nuevo a df, estamos actualizando el DataFrame original para que ya no contenga esas filas.
print(df)

# Eliminando filas duplicadas
df = df.drop_duplicates() 
# Esto elimina las filas duplicadas del DataFrame. El método drop_duplicates() devuelve un nuevo DataFrame sin las filas duplicadas, y al asignarlo de nuevo a df, estamos actualizando el DataFrame original para que ya no contenga esas filas duplicadas.

# Creando un CSV con el dataframe resultante (limpio)
df.to_csv("14- Problemas_archivos_resueltos\\datos_limpios.csv")
