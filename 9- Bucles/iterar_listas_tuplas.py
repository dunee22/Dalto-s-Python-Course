
# Que es un elemento iterable? Es un elemento que se puede recorrer o iterar utilizando un bucle, como un for o un while. En Python, los elementos iterables incluyen listas, tuplas, conjuntos, diccionarios, cadenas de texto y otros objetos que implementan el protocolo de iteración. Estos elementos permiten acceder a sus elementos individuales uno por uno, lo que facilita la manipulación y el procesamiento de datos en programas.

animales = ["perro", "gato", "conejo", "hamster", "tucan"]

numeros = [13, 29, 37, 44, 55]

# Iterar sobre la lista de animales utilizando un bucle for
for animal in animales:
    print(f"Ahora la variable animal es igual a: {animal}")

# La variable animal, se crea para el bucle y toma el valor de cada elemento de la lista en cada iteración del bucle, lo que permite realizar operaciones con cada uno de ellos. En este caso, se imprime el nombre del animal en cada iteración.

# Iterar sobre la lista de números utilizando un bucle for
for numero in numeros:
    print(f"Ahora la variable numero es igual a: {numero * 10}")

# Podemos iterar dos listas al mismo tiempo utilizando la función zip() para combinar los elementos de ambas listas en pares. Esto nos permite realizar operaciones con los elementos correspondientes de cada lista en cada iteración del bucle.
for animal, numero in zip(animales, numeros):
    print(f"El animal es: {animal} y el número es: {numero}")

# En este ejemplo, la función zip() combina los elementos de las listas animales y numeros en pares, y el bucle for itera sobre estos pares, asignando el valor de cada elemento a las variables animal y numero en cada iteración. Luego, se imprime el nombre del animal junto con el número correspondiente.

# Podemos usar range() para iterar sobre los índices de una lista y acceder a los elementos utilizando esos índices. Esto es útil cuando necesitamos modificar los elementos de la lista o realizar operaciones basadas en su posición.
for num in range(20):
    print(f"El número actual es: {num}")
# En este ejemplo, el bucle for itera sobre un rango de números del 0 al 19, y en cada iteración, se imprime el número actual. La función range() genera una secuencia de números que se pueden usar para controlar el número de iteraciones del bucle.

# Forma no optima de recorrer una lista con su indice
for i in range(len(animales)):
    print(f"El animal en la posición {i} es: {animales[i]}")

# Forma optima de recorrer una lista con su indice utilizando enumerate()
for num in enumerate(numeros):
    indice = num[0]
    valor = num[1]
    print(f"El número en la posición {indice} es: {valor}")
# En este ejemplo, la función enumerate() se utiliza para obtener tanto el índice como el valor de cada elemento en la lista numeros. El bucle for itera sobre los pares de índice y valor generados por enumerate(), asignando el índice a la variable indice y el valor a la variable valor. Luego, se imprime el número junto con su posición en la lista. Esta forma es más eficiente y legible que usar range() para acceder a los elementos por su índice.

# Este codigo se puede hacer mas limpio y es la forma recomendada de usar enumerate() utilizando el desempaquetado de tuplas para asignar directamente el índice y el valor a las variables dentro del bucle for.
for indice, valor in enumerate(numeros):
    print(f"El número en la posición {indice} es: {valor}")
# En este ejemplo, el bucle for itera sobre los pares de índice y valor generados por enumerate(), asignando directamente el índice a la variable indice y el valor a la variable valor. Luego, se imprime el número junto con su posición en la lista. Esta forma es más limpia y legible que la anterior, ya que evita la necesidad de acceder a los elementos de la tupla utilizando índices.

# Usando for/else
for numero in numeros:
    print(f"El número actual es: {numero}")
else:
    print("Fin del bucle!")
# En este ejemplo, el bucle for itera sobre cada número en la lista numeros, imprimiendo el número actual en cada iteración. Después de que el bucle ha terminado de iterar sobre todos los elementos de la lista, se ejecuta el bloque else, que imprime "Fin del bucle!". El bloque else se ejecuta solo si el bucle for se completa sin interrupciones, como un break. Si se utiliza un break dentro del bucle for, el bloque else no se ejecutará.

