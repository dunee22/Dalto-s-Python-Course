
# Creando una funcion simple
# def saludar():
#    print("Hola, bienvenido a mi programa!")

# Ejecutando la funcion simple
# saludar() 

# Creando una funcion con parametros
def saludar(nombre, sexo):
    sexo = sexo.lower()
    if (sexo == "mujer"):
        adjetivo = "reina"
    elif (sexo == "hombre"):
        adjetivo = "titan"
    else:
        adjetivo = "crack"
    
    
    print(f"Hola {nombre}, mi {adjetivo} ¿Como estas?")


# Ejecutando la funcion con parametros
saludar("Dalto", "hOmbre")
saludar("Maria", "mujEr")
saludar("Jino", "otro")



# Creando una funcion que devuelve valores
def crear_contraseña_random(num):
    chars = "abcdefghij"

    num_entero = str(num)
    num = int(num_entero[0])

    c1 = num - 2
    c2 = num
    c3 = num - 5

    contraseña = f"{chars[c1]}{chars[c2]}{chars[c3]}{num*2}"

    return contraseña,num

# Return es una palabra reservada que se utiliza para devolver un valor desde una funcion. Cuando se ejecuta una funcion, el programa busca la palabra return y devuelve el valor que se encuentra despues de ella. Si la funcion no tiene una palabra return, entonces devuelve None por defecto. De esta forma podemos trabajar con el resultado de una funcion y almacenarlo en una variable, o utilizarlo directamente en otras partes de nuestro programa.

# Desempaquetando la funcion que devuelve valores e imprimiendo el resultado
password, primer_num = crear_contraseña_random(250) 
print(f"Tu nueva contraseña es: {password}")
print(f"El número utilizado para crearla fue: {primer_num}")

#Estas ultimas lineas de codigo son un ejemplo de como podemos utilizar el resultado de una funcion que devuelve valores. En este caso, la funcion crear_contraseña_random devuelve una contraseña generada a partir del numero que le pasamos como parametro, y tambien devuelve el numero utilizado para crearla. Al ejecutar la funcion, almacenamos ambos valores en las variables password y primer_num, y luego los imprimimos en pantalla y posteriormente podemos utilizarlos en otras partes de nuestro programa si lo necesitamos.


