
#Los condicionales if-else nos permiten ejecutar diferentes bloques de código dependiendo de si una condición es verdadera o falsa.
#La estructura básica de un condicional if-else es la siguiente:
# if condicion:
#     bloque de código si la condición es verdadera
# else:
#     bloque de código si la condición es falsa


#Ejemplo 1: Verificar si una persona es mayor de edad
edad = 18
if edad >= 18:
    print("Eres mayor de edad.")
else:
    print("Eres menor de edad.")    


#Ejemplo 2: Verificar si la contraseña es correcta
contraseña_correcta = "abc123"
contraseña_ingresada = "abc123"
if contraseña_ingresada == contraseña_correcta:
    print("Contraseña correcta. Acceso concedido.")
else:
    print("Contraseña incorrecta. Acceso denegado.")


