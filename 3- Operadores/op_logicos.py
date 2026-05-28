#AND 
# Este operador devuelve True si ambas condiciones son verdaderas, de lo contrario devuelve False.
Resultado = True & True # Devuelve True
Resultado2 = True & False # Devuelve False
Resultado3 = False & True # Devuelve False
Resultado4 = False & False # Devuelve False


#OR
# Este operador devuelve True si al menos una de las condiciones es verdadera, de lo contrario devuelve False.
Resultado5 = True | True # Devuelve True
Resultado6 = True | False # Devuelve True   
Resultado7 = False | True # Devuelve True
Resultado8 = False | False # Devuelve False


#NOT
# Este operador devuelve el valor opuesto de la condición. Si la condición es verdadera, devuelve False; si es falsa, devuelve True.    
Resultado9 = not True # Devuelve False
Resultado10 = not False # Devuelve True


#Ejemplo de uso de operadores lógicos en una condición
edad = 25
tiene_licencia = True
if edad >= 18 and tiene_licencia:
    print("Puedes conducir.")
else:
    print("No puedes conducir.")


#Ejemplo de uso de operadores lógicos en una condición con OR
hora = 10
if hora < 12 or hora > 18:
    print("Es un buen momento para salir a caminar.")
else:
    print("Es mejor quedarse en casa.")


#Ejemplo de uso de operadores lógicos en una condición con NOT
luz_roja = True
if not luz_roja:
    print("Puedes cruzar la calle.")
else:
    print("No puedes cruzar la calle, locote.")


