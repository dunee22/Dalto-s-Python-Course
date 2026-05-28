
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Creando una funcion lambda que multiplica por 2
multiplicar_por_dos = lambda x: x * 2

print(multiplicar_por_dos(5))

# Las funciones lambda son funciones anonimas que se pueden crear de forma rapida y sencilla. Se utilizan principalmente para realizar operaciones simples y se definen utilizando la palabra clave lambda seguida de los parametros y el cuerpo de la funcion. En este ejemplo, la funcion lambda multiplicar_por_dos recibe un parametro x y devuelve el resultado de multiplicar ese parametro por 2. Al llamar a la funcion con el valor 5, obtenemos el resultado 10. Las funciones lambda son utiles cuando necesitamos una funcion simple para realizar una tarea especifica sin tener que definir una funcion completa con un nombre y nos hacen return automaticamente.


# Creando funcion que diga si un numero es par
#def es_par(num):
#    if num%2 == 0:
#        return True
# Usando filter para filtrar los numeros pares de una lista utilizando la funcion es_par

# HAciendo la misma funcion pero con una funcion lambda
numeros_pares = filter(lambda num: num%2 == 0, numeros)
print(list(numeros_pares))