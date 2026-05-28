
diccionario = {
    "nombre" : "Alex",
    "apellido" : "Mc",
    "edad" : 30,
}

for clave in diccionario:
    print(f"Ahora la variable clave es igual a: {clave}")
    print(f"El valor de la clave {clave} es: {diccionario[clave]}")
# En este ejemplo, el bucle for itera sobre las claves del diccionario, asignando cada clave a la variable clave en cada iteración. Luego, se imprime el valor de la clave utilizando diccionario[clave], lo que permite acceder al valor asociado a esa clave en el diccionario.

# Para iterar sobre las claves y valores de un diccionario, podemos utilizar el método items() del diccionario, que devuelve una vista de los pares clave-valor. Esto nos permite acceder tanto a la clave como al valor en cada iteración del bucle for.
for datos in diccionario.items():
    key = datos[0]
    value = datos[1]
    print(f"La clave es igual a: {key} y el valor es igual a: {value}")
