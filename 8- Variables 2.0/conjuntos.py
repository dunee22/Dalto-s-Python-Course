
# Creando un conjunto con set()
conjunto = set(["dato1", "dato2", "dato3"]) # La función set() se utiliza para crear un conjunto a partir de un iterable, como una lista. En este caso, se crea un conjunto a partir de una lista que contiene los elementos "dato1", "dato2" y "dato3". El resultado es un conjunto que contiene esos mismos elementos.

# Metiendo un conjunto dentro de otro conjunto
conjunto1 = frozenset(["dato1", "dato2"]) # La función frozenset() se utiliza para crear un conjunto inmutable a partir de un iterable, como una lista. En este caso, se crea un conjunto inmutable a partir de una lista que contiene los elementos "dato1" y "dato2". El resultado es un conjunto inmutable que contiene esos mismos elementos.
conjunto2 = {conjunto1, "dato3", "dato4"} # Se crea un conjunto llamado conjunto2 que contiene el conjunto inmutable conjunto1, así como los elementos "dato3" y "dato4". Esto demuestra que es posible incluir un conjunto dentro de otro conjunto, siempre y cuando el conjunto interno sea inmutable (como un frozenset) para garantizar la integridad del conjunto externo.


# La teoria de conjuntos es una rama de las matematicas que se ocupa del estudio de los conjuntos, que son colecciones de objetos. En Python, los conjuntos se implementan como una estructura de datos llamada set, que permite almacenar elementos únicos y realizar operaciones como la unión, intersección y diferencia entre conjuntos. La teoría de conjuntos es fundamental para comprender conceptos como la lógica, la probabilidad y la teoría de la computación, y tiene aplicaciones en diversas áreas de las ciencias y las matemáticas.
# Los subconjuntos son conjuntos que están completamente contenidos dentro de otro conjunto. En otras palabras, un subconjunto es un conjunto cuyos elementos también son elementos de otro conjunto. Por ejemplo, si tenemos un conjunto A = {1, 2, 3} y un conjunto B = {1, 2}, entonces B es un subconjunto de A, ya que todos los elementos de B (1 y 2) también están presentes en A. En Python, podemos verificar si un conjunto es un subconjunto de otro utilizando el método issubset() o el operador <=.
# Los superconjuntos son conjuntos que contienen a otro conjunto como un subconjunto. En otras palabras, un superconjunto es un conjunto que incluye todos los elementos de otro conjunto. Por ejemplo, si tenemos un conjunto A = {1, 2} y un conjunto B = {1, 2, 3}, entonces B es un superconjunto de A, ya que B contiene todos los elementos de A (1 y 2) además de otros elementos (3). En Python, podemos verificar si un conjunto es un superconjunto de otro utilizando el método issuperset() o el operador >=.

#Ejemplo
conjunto1 = {1, 2, 3}
conjunto2 = {1, 2}

resultado = conjunto2.issubset(conjunto1) # El método issubset() se utiliza para verificar si un conjunto es un subconjunto de otro conjunto. En este caso, se verifica si conjunto2 es un subconjunto de conjunto1. El resultado será True, ya que todos los elementos de conjunto2 (1 y 2) también están presentes en conjunto1.
resultado2 = conjunto1.issuperset(conjunto2) # El método issuperset() se utiliza para verificar si un conjunto es un superconjunto de otro conjunto. En este caso, se verifica si conjunto1 es un superconjunto de conjunto2. El resultado será True, ya que conjunto1 contiene todos los elementos de conjunto2 (1 y 2) además de otros elementos (3).

print(resultado) # Imprime el resultado de la verificación, que es True en este caso, indicando que conjunto2 es un subconjunto de conjunto1.
print(resultado2) # Imprime el resultado de la verificación, que es True en este caso, indicando que conjunto1 es un superconjunto de conjunto2.


# Verificar si hay unun numero o elemento en comun entre dos conjuntos se puede hacer utilizando el método isdisjoint() o el operador &. El método isdisjoint() devuelve True si los conjuntos no tienen elementos en común, mientras que el operador & devuelve un nuevo conjunto que contiene solo los elementos que están presentes en ambos conjuntos. Por ejemplo, si tenemos dos conjuntos A = {1, 2, 3} y B = {4, 5, 6}, entonces A.isdisjoint(B) devolverá True, ya que no hay elementos en común entre A y B. Por otro lado, si tenemos A = {1, 2, 3} y B = {3, 4, 5}, entonces A.isdisjoint(B) devolverá False, ya que el elemento 3 está presente en ambos conjuntos. En este caso, A & B devolverá {3}, que es el conjunto de elementos comunes entre A y B.

conjuntoA = {1, 2, 3}
conjuntoB = {4, 5, 6}

print(conjuntoA.isdisjoint(conjuntoB)) # Imprime el resultado de la verificación, que es True en este caso, indicando que conjuntoA y conjuntoB no tienen elementos en común.
