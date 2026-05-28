
# Una funcion es uun fragmento de codigo que podemos reutilizar, es decir, podemos llamarla varias veces a lo largo de nuestro programa sin necesidad de escribir el mismo codigo una y otra vez. Las funciones pueden recibir parametros de entrada y pueden devolver un resultado.

# Las funciones built-in o integradas son aquellas que ya vienen definidas en el lenguaje de programacion y que podemos utilizar sin necesidad de importarlas o definirlas nosotros mismos. Estas funciones nos permiten realizar tareas comunes de manera sencilla y eficiente.

numeros = [4, 7, 1, 32, 42]


# La funcion max() nos devuelve el valor maximo de una secuencia de datos, en este caso, el numero mas grande de la lista numeros.
maximo = max(numeros)
print("El numero mayor es:", maximo) 


# La funcion min() nos devuelve el valor minimo de una secuencia de datos, en este caso, el numero mas pequeño de la lista numeros.
minimo = min(numeros)
print("El numero menor es:", minimo)


# La funcion round() nos permite redondear un numero a un numero especifico de decimales. En este caso, redondeamos el numero 3.14159 a 2 decimales.
pi = 3.14159
pi_redondeado = round(pi, 2)
print("Pi redondeado a 2 decimales es:", pi_redondeado)


# La funcion bool() nos permite convertir un valor a un valor booleano (True o False). En este caso, convertimos el numero 0 a un valor booleano, lo cual devuelve False, ya que 0 es considerado un valor falso en Python. Cualquier otro numero diferente de 0 seria considerado un valor verdadero (True). Otros valores que dan False son: None, False, 0.0, 0j, '', [], (), {}, set(), range(0).
valor = 0
print("El valor booleano de 0 es:", bool(valor))


# La funcion all() nos devuelve True si todos los elementos de una secuencia son verdaderos (True). En este caso, como todos los numeros de la lista numeros son diferentes de 0, la funcion all() devuelve True. Si hubiera algun numero 0 en la lista, la funcion all() devolveria False, ya que 0 es considerado un valor falso (False) en Python.
print("Todos los numeros son verdaderos?", all(numeros))


# La funcion sum() nos devuelve la suma de todos los elementos de una secuencia. En este caso, la funcion sum() devuelve la suma de todos los numeros de la lista numeros, que es 86.
suma = sum(numeros)
print("La suma de los numeros es:", suma)
# Debemos tener cuidado ya que la funcion sum() solo funciona con secuencias de datos que contengan numeros. Si intentamos usarla con una secuencia que contenga otro tipo de datos, como por ejemplo, una lista de cadenas de texto, obtendremos un error.


