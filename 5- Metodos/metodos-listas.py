
# List es una funcion que nos permite crear una lista de elementos, que pueden ser de cualquier tipo de dato, como numeros, cadenas, booleanos, etc. Las listas se crean usando corchetes [] y los elementos se separan por comas.

# Esta forma de crear una lista es un poco mas larga que la forma directa usando corchetes, pero es util para cuando queremos hacer una lista vacía y luego agregarle elementos, o cuando queremos crear una lista a partir de otra lista o de un iterable.
mi_lista = list([1, 2, 3, "Hola", True, 3.14]) # Devuelve [1, 2, 3, 'Hola', True, 3.14]


# Esta forma de crear una lista actualmente no es tan comun, ya que es mas facil crear una lista usando los corchetes directamente, como se muestra a continuacion:
lista = [1, 2, 3, "Hola", True, 3.14]   


# El metodo dir nos muestra los metodos disponibles para un tipo de dato, en este caso para las listas
# print(dir(mi_lista2))


# El metodo len devuelve la longitud de la lista, es decir, el numero de elementos que contiene
cantidad_elementos = len(lista) # Devuelve 6
print(cantidad_elementos)


# El metodo append agrega un elemento al final de la lista
lista.append(" jajatl jajatl") # Devuelve [1, 2, 3, 'Hola', True, 3.14, ' jajatl jajatl']


# El metodo insert agrega un elemento en una posicion especifica de la lista, desplazando los elementos a la derecha
lista.insert(2, "SI TOMATES") # Devuelve [1, 2, 'SI TOMATES', 3, 'Hola', True, 3.14, ' jajatl jajatl']


# El metodo extend agrega los elementos de una lista a otra lista, es decir, concatena dos listas, o directamente agregamos elementos a la lista
lista.extend([False, 2026]) # Devuelve [1, 2, 'SI TOMATES', 3, 'Hola', True, 3.14, ' jajatl jajatl', False, 2026]


# El metodo pop elimina un elemento de la lista y lo devuelve, si no se especifica un indice, elimina el ultimo elemento de la lista
lista.pop() # Devuelve 2026 y elimina el ultimo elemento de la lista, quedando [1, 2, 'SI TOMATES', 3, 'Hola', True, 3.14, ' jajatl jajatl', False]


# El metodo remove elimina la primera ocurrencia de un elemento en la lista, si el elemento no se encuentra en la lista, se genera un error
lista.remove("SI TOMATES") # Devuelve None y elimina la primera ocurrencia de "SI TOMATES" en la lista, quedando [1, 2, 3, 'Hola', True, 3.14, ' jajatl jajatl', False]


# El metodo clear elimina todos los elementos de la lista, dejando una lista vacía
#lista.clear() # Devuelve None y elimina todos los elementos de la lista, quedando []


# El metodo sort ordena los elementos de la lista de menor a mayor, o de acuerdo al orden alfabetico, dependiendo del tipo de dato de los elementos. Si la lista contiene elementos de tipo string, se ordenan alfabeticamente, si la lista contiene elementos de tipo numerico, se ordenan de menor a mayor. Si la lista contiene elementos de tipo booleano, se ordenan de False a True. Si la lista contiene elementos de diferentes tipos de datos, se genera un error a excepcion de que los elementos sean comparables entre si, como por ejemplo numeros y booleanos, que se ordenan de False a True.
lista2 = [True,3, 1, 2, 5, 4,False]
lista2.sort() # Devuelve None y ordena los elementos de la lista, quedando [1, 2, 3, 4, 5]
print(lista2)

# Para ordenarlos de manera inversa podemos usar el parametro reverse=True
lista2.sort(reverse=True) # Devuelve None y ordena los elementos de la lista de manera inversa, quedando [5, 4, 3, 2, 1]

# El parametro reverse invierte el orden de los elementos de la lista, es decir, si la lista esta ordenada de menor a mayor, al usar reverse=True se ordena de mayor a menor, y viceversa. Si la lista no esta ordenada, al usar reverse=True se invierte el orden de los elementos de la lista, sin importar el tipo de dato de los elementos.
# lista2.reverse() # Devuelve None y invierte el orden de los elementos de la lista, quedando [1, 2, 3, 4, 5]



print(lista)
print(lista2)