
import re

texto =  '''Hola maestro, esta es la cadena 1 co. como estas mi capitan? 
Esta es la linea 222 de texto
Y Esta es la final (linea 3 ) definitiva mi capitan'''

# Buscando la palabra "Hola"
resultado = re.search("Hola", texto)

# Haciendo una busqueda simple
resultado = re.findall("esta", texto, re.IGNORECASE) # IGNORECASE para ignorar mayusculas y minusculas

# \d --> Busca dígitos numericos del 0 al 9
resultado = re.findall(r"\d", texto) # r --> indica que la cadena es una cadena sin formato, lo que significa que los caracteres de escape se tratan literalmente

# En python, muchas expresiones regulares tiene su contrapartida con mayuscula, la cual normalemente hace lo contrario.

# \D --> Busca TODO MENOS dígitos numericos del 0 al 9
resultado = re.findall(r"\D", texto) 

# \w --> Busca caracteres alfanumericos [a-z , A-Z , 0-9 y _]
resultado = re.findall(r"\w", texto)

# \W --> Busca TODO MENOS caracteres alfanumericos [a-z , A-Z , 0-9 y _]
resultado = re.findall(r"\W", texto)

# \s --> Busca espacios en blanco --> Busca espacios, tabulaciones, saltos de linea
resultado = re.findall(r"\s", texto)

# \S --> Busca TODO MENOS espacios en blanco --> Busca espacios, tabulaciones, saltos de linea
resultado = re.findall(r"\S", texto)

# \n --> Busca saltos de linea 
resultado = re.findall(r"\n", texto)

# . --> Busca TODO MENOS saltos de linea 
resultado = re.findall(r".", texto)

# \ --> Cancela caracteres especiales , cancelando la funcion del punto y buscando puntos
resultado = re.findall(r"\.", texto)

# Armando una cadena que busque un numero, seguido de un punto y un espacio
resultado = re.findall(r"\d\.\s", texto)

# ^ --> Buscando el principio de una linea
resultado = re.findall(r"^Hola", texto) # Busca "Hola" al principio del texto

# ^ --> Buscando el principio de una linea
resultado = re.findall(r"^Esta", texto, flags=re.M) # Busca "Esta" al principio una linea y flags=re.M para indicar que se busque en cada linea no solo en la primera

# $ --> Buscando el final de una linea
resultado = re.findall(r"capitan$", texto) # Busca "capitan" al final de una linea

# {n} --> Buscando n cantidad de veces el caracter de la izquierda
resultado = re.findall(r"\d{3}\s", texto)

# {n.m} --> Buscando minimo n y maximo m cantidad de veces el caracter de la izquierda
resultado = re.findall(r"\d{1,5}\s", texto)

# | --> Buscando una cosa o la otra
resultado = re.findall(r"\d{1,5}|Hola", texto)
print(resultado)
