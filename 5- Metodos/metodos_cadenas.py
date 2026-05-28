
cadena1 = "Hola soy Alex Mc"
cadena2 = "Bienvenido piola"

# El comando dir nos muestra los metodos disponibles para un tipo de dato
# print(dir(cadena1))

# Para ejecutar un metodo, se escribe el nombre de la variable, seguido de un punto y el nombre del metodo, seguido de parentesis

# El metodo upper convierte la cadena a mayusculas
print(cadena1.upper())

# El metodo lower convierte la cadena a minusculas
print(cadena1.lower())

# El metodo title convierte la primera letra de cada palabra a mayuscula
print(cadena1.title())

# El metodo strip elimina los espacios en blanco al inicio y al final de la cadena
cadena3 = "   Hola soy Alex Mc   "
print(cadena3.strip())

# El metodo capitalize convierte la primera letra de la cadena a mayuscula y el resto a minuscula
print(cadena1.capitalize())

# El metodo find busca una subcadena dentro de la cadena y devuelve su posición, o -1 si no se encuentra
print(cadena1.find("M")) # Devuelve 14  

# El metodo index hace lo mismo que find pero lanza un error si no encuentra la subcadena
print(cadena1.index("M")) # Devuelve 14

# El metodo isnumeric devuelve True si la cadena contiene solo numeros, de lo contrario devuelve False
cadena4 = "12345"
print(cadena4.isnumeric()) # Devuelve True

# El metodo isalpha devuelve True si la cadena contiene solo letras, de lo contrario devuelve False 
print(cadena1.isalpha()) # Devuelve False porque contiene espacios y mayusculas

# El metodo count cuenta cuantas veces aparece una subcadena en la cadena
print(cadena1.count("o")) # Devuelve 2

# el metodo len devuelve la longitud de la cadena
print(len(cadena1)) # Devuelve 16

# El metodo startswith devuelve True si la cadena comienza con la subcadena especificada, de lo contrario devuelve False
print(cadena1.startswith("Ho")) # Devuelve True

# El metodo endswith devuelve True si la cadena termina con la subcadena especificada, de lo contrario devuelve False
print(cadena1.endswith("Mc")) # Devuelve True

# El metodo replace reemplaza todas las apariciones de una subcadena por otra subcadena
print(cadena1.replace("Alex", "Juan")) # Devuelve "Hola soy Juan Mc"

# El metodo split divide la cadena en una lista de subcadenas usando un separador especificado (por defecto es el espacio)
cadena_separada = cadena1.split() # Devuelve ['Hola', 'soy', 'Alex', 'Mc']
print(cadena_separada[2]) # Devuelve 'Alex' porque accedemos al tercer elemento de la lista separada

#Algunos de estos metodos, no son metodos de las cadenas, sino funciones globales que pueden ser usadas con cualquier tipo de dato, como len() que devuelve la longitud de la cadena.
