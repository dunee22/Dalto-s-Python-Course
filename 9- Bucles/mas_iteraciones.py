
frutas = ["banana", "pera", "manzana", "naranja", "kiwi", "durazno", "sandia"]

# Evitando que se coma una manzana con la sentencia continue
for fruta in frutas:
    if fruta == "manzana":
        continue
    print(f"Me comí una {fruta}!")

# Evitando que el bucle siga ejecutandose con break (si hay un else tampoco se ejecuta)
for fruta in frutas:
    if fruta == "kiwi":
        break
    print(f"Me comí una {fruta}!")


# Iterando cadena de texto
cadena = " Hola, Alex!"
for letra in cadena:
    print(letra)

# For en una sola linea de codigo
numeros = [2, 3, 5, 10]
numeros_duplicados = [x * 2 for x in numeros]
print(numeros_duplicados)
# Esto se explica de forma sencilla: la expresión x * 2 se evalúa para cada elemento x en la lista numeros, y el resultado se almacena en una nueva lista llamada numeros_duplicados. En este caso, cada número en la lista original se duplica, por lo que obtenemos una nueva lista con los valores [4, 6, 10, 20]. Esta sintaxis es conocida como comprensión de listas (list comprehension) y es una forma concisa y eficiente de crear nuevas listas a partir de iterables existentes.


