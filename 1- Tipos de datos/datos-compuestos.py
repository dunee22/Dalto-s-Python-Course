
# La lista es un tipo de dato compuesto que puede contener elementos de diferentes tipos. Se define con corchetes []. Es un tipo de array mutable, lo que significa que se pueden modificar sus elementos después de haber sido creada.
lista = ["Alex", "Mc", 1.72, True] 
print(lista[0]) # Imprime "Alex"
print(lista[1]) # Imprime "Mc"

print(f"Mi apellido es: {lista[1]}") # Imprime "Mi apellido es: Mc"

#El indice de una lista o tupla comienza en 0, por lo que el primer elemento se encuentra en la posición 0, el segundo en la posición 1, y así sucesivamente.


# La tupla es otro tipo de dato compuesto que también puede contener elementos de diferentes tipos. Se define con paréntesis (). A diferencia de las listas, las tuplas son inmutables, lo que significa que no se pueden modificar después de haber sido creada.
tupla = ("Alex", "Mc", 1.72, True)
print(tupla[0]) # Imprime "Alex"
print(tupla[1]) # Imprime "Mc"

print(f"Mi apellido es: {tupla[1]}") # Imprime "Mi apellido es: Mc"

lista[0] = "Juan" # Esto es válido, ya que las listas son mutables
# tupla[0] = "Juan" # Esto no es válido, ya que las tuplas son inmutables

print(lista[0]) # Imprime "Juan"


#Los conjuntos o set son un tipo de dato compuesto que no permite elementos duplicados y no mantiene un orden específico. Se definen con llaves {}. Son inmutables, lo que significa que no se pueden modificar después de haber sido creada, pero se pueden agregar o eliminar elementos utilizando métodos específicos.
#Creando un conjunto (set) 
conjunto = {"Alex", "Mc", 1.72, True} 
print(conjunto) # Imprime el conjunto, pero el orden de los elementos puede variar cada vez que se ejecute el programa

#No podemos acceder a los elementos de un conjunto por índice, ya que no mantienen un orden específico. Sin embargo, podemos verificar si un elemento está presente en el conjunto utilizando el operador "in".
print("Alex" in conjunto) # Imprime True


#Los diccionarios o dict son un tipo de dato compuesto que almacena pares de clave-valor. Se definen con llaves {}. Son mutables, lo que significa que se pueden modificar después de haber sido creada.
#Creando un diccionario (dict)
diccionario = {
    "nombre": "Alex",
    "apellido": "Mc",
    "altura": 1.72,
    "esta_emocionado": True
    }
print(diccionario) # Imprime el diccionario con sus claves y valores
print(diccionario["nombre"]) # Imprime "Alex"
