
# Forma no optima de sumar valores
#def suma (lista)
#    numeros_sumados = 0
#   for numero in lista:
#        numeros_sumados = numeros_sumados + numero
#    return numeros_sumados

#resultado = suma([1,2,3,4,5])


# Usando el parametro *args para sumar valores de forma optima
def suma (nombre, *numeros):
    return f"Hola {nombre}, la suma de los numeros es: {sum(numeros)}"

resultado = suma("Alex", 1,2,3,4,5)
print(resultado)

# El parametro *args es una forma de pasar un numero variable de argumentos a una funcion. Cuando se utiliza *args en la definicion de una funcion, se crea una tupla con todos los argumentos que se le pasan a la funcion, excepto el primer argumento que es el nombre en este caso. Esto nos permite pasar cualquier cantidad de numeros a la funcion sin tener que preocuparnos por el numero exacto de argumentos que se le van a pasar. En este ejemplo, la funcion suma recibe un nombre y luego un numero variable de numeros, y devuelve un mensaje con el resultado de la suma de esos numeros.