#Definición de variable con camelCase
nombreCompleto = "Alex Mc"

#Definición de variable con snake_case, que es la convención recomendada en Python
nombre_completo = "Alex Mc"

#Concatenación de cadenas con el operador +
bienvenida = "Hola, " + nombre_completo + "! Bienvenido a Python."
print(bienvenida)

# También puedes usar f-strings para una sintaxis más limpia y es la recomendada en Python 3.6 y posteriores
bienvenida_fstring = f"Hola, {nombre_completo}! Bienvenido a Python."
print(bienvenida_fstring)

# Operadores de pertenencia (in, not in)
print("Alex" in bienvenida)  # True
print("Python" not in bienvenida)  # False

