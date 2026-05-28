
# Para pedirle un dato al usuario podemos usar la funcion input, que nos permite mostrar un mensaje al usuario y esperar a que el usuario ingrese un dato por teclado, y luego devuelve ese dato como una cadena de texto (string).
# El mensaje que se le muestra al usuario es opcional, si no se especifica un mensaje, se mostrara un mensaje por defecto que es "Ingrese un valor: ".

nombre = input("Ingrese su nombre: ") # Devuelve el valor ingresado por el usuario como una cadena de texto
print(f"Hola {nombre}!") # Imprime un saludo al usuario usando el valor ingresado


# Si queremos convertir el valor ingresado por el usuario a otro tipo de dato, como por ejemplo un numero entero, podemos usar la funcion int para convertir la cadena de texto a un numero entero, o la funcion float para convertir la cadena de texto a un numero decimal.
numero = input("Ingrese un numero: ") # Devuelve el valor ingresado por el usuario como una cadena de texto

numero_entero = int(numero) # Convierte la cadena de texto a un numero entero
resultado = numero_entero * 2 # Multiplica el numero entero por 2
print(f"El numero ingresado es: {numero_entero} y el resultado de multiplicarlo por 2 es: {resultado}")


numero_flotante = float(numero) # Convierte la cadena de texto a un numero flotante o decimal
print(f"El numero ingresado como flotante es: {numero_flotante}")


# Podemos pedir directamente un numero al usuario usando la funcion int o float para convertir el valor ingresado a un numero, pero si el usuario ingresa un valor que no se puede convertir a un numero, se generara un error, por lo que es recomendable usar la funcion input para pedir el dato al usuario y luego convertirlo a un numero usando int o float, para evitar errores en caso de que el usuario ingrese un valor no valido.