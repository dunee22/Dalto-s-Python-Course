# Teniendo en cuenta que una persona promedio tarda 2 segundos en decir una palabra, escribir un programa que le pida al usuario que diga algun texto y calcular cuanto tardaria en decir esa frase y cuantas palabras dijo (Ejercicio A)

print("------------")
texto_usuario = input("Ingrese un texto: ") # Devuelve el valor ingresado por el usuario como una cadena de texto
print("------------")

texto_split = texto_usuario.split() # El metodo split divide una cadena de texto en partes, usando un separador especifico, que por defecto es el espacio en blanco, y devuelve una lista con las partes divididas. En este caso, al usar el metodo split sin especificar un separador, se divide el texto ingresado por el usuario en palabras, usando el espacio en blanco como separador, y devuelve una lista de palabras.


tiempo_en_segundos = len(texto_split) / 2 

# Pedirle al usuario que diga algun texto y calcular cuanto tardaria en decir esa frase y cuantas palabras dijo (Ejercicio A)
# Si el numero de palabras es mayor a 60, mostrar un mensaje diciendo "Oye no te pases, tampoco te pedi un testamento)" (Ejercicio B)
# Teniendo en mente que Dalto habla 30% mas rapido que una persona promedio, calcular cuanto tardaria Dalto en decir el mismo texto ingresado por el usuario (Ejercicio C)

velocidad_dalto = tiempo_en_segundos - (tiempo_en_segundos * .30)
if len(texto_split) < 60:
    print(f"El tiempo estimado para leer el texto ingresado es de {tiempo_en_segundos} segundos y el numero de palabras dichas es de {len(texto_split)}")
    print("------------")
    print(f"Si el texto ingresado lo dijera Dalto, el tiempo estimado para leerlo seria de {velocidad_dalto} segundos")  
    print("------------")
else:
    print("Oye no te pases, tampoco te pedi un testamento)")
    print("------------")
    










