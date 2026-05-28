
# import modulo_saludar as m_saludar
#as permite asignar un alias al módulo para facilitar su uso. En este caso, se ha asignado el alias "m_saludar" al módulo "modulo_saludar". De esta manera, en lugar de escribir "modulo_saludar.saludo()", se puede escribir "m_saludar.saludo()".

#saludo = m_saludar.saludo("Dunee")
#print(saludo)

# Namespace: Es el espacio de nombres donde se encuentran las funciones, variables, etc. de un módulo. Para acceder a ellos, se utiliza el nombre del módulo seguido de un punto y el nombre de la función o variable. Por ejemplo: m_saludar.saludo().

# Podemos importar solo una función específica de un módulo utilizando la sintaxis "from modulo import funcion". Esto nos permite usar la función directamente sin necesidad de prefijarla con el nombre del módulo. Igualmente, podemos importar varias funciones en una sola línea, separadas por una coma. Por ejemplo:

from modulo_saludar import saludo, saludo_raro
# Igualmente como en el otro ejemplo podemos usar as para asignar un alias a las funciones importadas si lo deseamos.

saludo = saludo("Dunee")
print(saludo)

saludo_raro = saludo_raro("Tunas")
print(saludo_raro)