
# Creando una tupla
datos_en_tupla = ("Alex", "Mc", 1000000)

# Desempaquetando una tupla
nombre, apellido, dinero = datos_en_tupla  
# El proceso de desempaquetado consiste en asignar cada elemento de la tupla a una variable individual. En este caso, la primera posición de la tupla se asigna a la variable nombre, la segunda posición se asigna a la variable apellido y la tercera posición se asigna a la variable dinero. Esto permite acceder a cada elemento de la tupla de manera más directa y legible.

print(nombre) # Imprime el valor de la variable nombre, que es "Alex"
print(apellido) # Imprime el valor de la variable apellido, que es "Mc"

# Esto funciona tambien para listas, pero no para diccionarios, ya que los diccionarios no tienen un orden fijo de elementos, por lo que no se puede garantizar que el desempaquetado asigne los valores correctos a las variables correspondientes. En cambio, las tuplas y las listas sí tienen un orden fijo de elementos, lo que permite el desempaquetado de manera segura.