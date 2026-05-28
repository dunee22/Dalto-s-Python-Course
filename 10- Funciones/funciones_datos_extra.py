
# Creando una funcion de 3 parametros
#def frase(nombre,apellido,adjetivo):
#    return f"{nombre} {apellido} eres un {adjetivo}"


# Utilizando keywords arguments para llamar a la funcion
#frase_resultante = frase(adjetivo="genio", nombre="Alex", apellido="Dalto")
#print(frase_resultante)

# Los keywords arguments son una forma de llamar a una funcion utilizando el nombre de los parametros en lugar de su posicion. Esto nos permite pasar los argumentos en cualquier orden, siempre y cuando utilicemos el nombre correcto de cada parametro. En este ejemplo, la funcion frase recibe tres parametros: nombre, apellido y adjetivo. Al llamar a la funcion, utilizamos keywords arguments para pasar los valores de cada parametro, lo que hace que el codigo sea mas legible y facil de entender.


# Creando la misma funcion pero con un parametro opcional y un valor por defecto
def frase (nombre,apellido,adjetivo = "tonto"):
    return f"{nombre} {apellido} eres un {adjetivo}"

frase_resultante = frase("Alex", "Dalto", adjetivo="genio")
print(frase_resultante)

# En este ejemplo, la funcion frase tiene un parametro adjetivo que tiene un valor por defecto de "tonto". Esto significa que si no se le pasa un valor para ese parametro al llamar a la funcion, entonces se utilizara el valor por defecto. Sin embargo, si se le pasa un valor para ese parametro, como en este caso con adjetivo="genio", entonces se utilizara ese valor en lugar del valor por defecto. Esto nos permite tener una funcion mas flexible y adaptable a diferentes situaciones, ya que podemos elegir si queremos utilizar el valor por defecto o pasar un valor personalizado para ese parametro.


