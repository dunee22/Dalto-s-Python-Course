
# Creando un diccionario con dict()
diccionario = dict(nombre="Alex", apellido="Mc", edad=30) # La función dict() se utiliza para crear un diccionario a partir de pares clave-valor. En este caso, se crea un diccionario con las claves "nombre", "apellido" y "edad", y sus respectivos valores "Alex", "Mc" y 30. El resultado es un diccionario que contiene esos mismos pares clave-valor.
print(diccionario) # Imprime el diccionario creado.

# Las listas no pueden ser claves en un diccionario porque las listas son mutables, lo que significa que su contenido puede cambiar después de haber sido creada. En cambio, las claves de un diccionario deben ser inmutables, como cadenas de texto, números o tuplas, para garantizar la integridad del diccionario y evitar problemas al acceder a los valores asociados a esas claves. Si intentamos usar una lista como clave en un diccionario, Python generará un error de tipo TypeError.
# Para esto usamos frozenset, que es una versión inmutable de un conjunto (set) en Python. Un frozenset no puede ser modificado después de su creación, lo que lo hace adecuado para ser utilizado como clave en un diccionario. Al usar un frozenset como clave, podemos garantizar que la clave no cambiará y que el diccionario funcionará correctamente al acceder a los valores asociados a esa clave.

diccionario_con_frozenset = {frozenset([1, 2, 3]): "valor asociado a la clave frozenset"} # Se crea un diccionario llamado diccionario_con_frozenset que tiene como clave un frozenset que contiene los elementos 1, 2 y 3, y como valor la cadena de texto "valor asociado a la clave frozenset". Esto demuestra cómo se puede usar un frozenset como clave en un diccionario para evitar problemas de mutabilidad.

# Creando diccionario con fromkeys()
diccionario3 = dict.fromkeys(["clave1", "clave2", "clave3"]) # La función fromkeys() se utiliza para crear un diccionario a partir de una secuencia de claves y un valor por defecto. En este caso, se crea un diccionario con las claves "clave1", "clave2" y "clave3", y el valor por defecto None. El resultado es un diccionario que contiene esas claves, cada una asociada al mismo valor por defecto.

print(diccionario3) # Imprime el diccionario creado con fromkeys(), que contiene las claves "clave1", "clave2" y "clave3", cada una asociada al valor None.
