
dictionario = {
    "nombre": "Alex",
    "edad": 30,
    "ciudad": "Mexico"
}

# El metodo keys devuelve una lista con las claves del diccionario
claves = dictionario.keys() # Devuelve dict_keys(['nombre', 'edad', 'ciudad'])
print(claves)

# Tambien nos sirve para iterar sobre las claves del diccionario.

# El metodo get devuelve el valor de una clave especifica del diccionario, si la clave no se encuentra en el diccionario, devuelve None o un valor por defecto que se le puede especificar como segundo parametro.
valor = dictionario.get("nombre") # Devuelve 'Alex'
valor_inexistente = dictionario.get("apellido") # Devuelve None
valor_inexistente_con_defecto = dictionario.get("apellido", "No se encuentra la clave") # Devuelve 'No se encuentra la clave'
print(valor)
print(valor_inexistente)
print(valor_inexistente_con_defecto)

# El metodo clear elimina todos los elementos del diccionario, dejando un diccionario vacio
# dictionario.clear() # Devuelve None y elimina todos los elementos del diccionario, quedando {}

# El metodo pop elimina un elemento del diccionario y lo devuelve, si no se especifica una clave, se genera un error
valor_eliminado = dictionario.pop("edad") # Devuelve 30 y elimina la clave "edad" del diccionario, quedando {'nombre': 'Alex', 'ciudad': 'Mexico'}
print(valor_eliminado)
print(dictionario)

# El metodo items devuelve una lista de tuplas con las claves y valores del diccionario
diccionario_iterable = dictionario.items() # Devuelve dict_items([('nombre', 'Alex'), ('ciudad', 'Mexico')])
print(diccionario_iterable)