
class Celular(): # Se utiliza PascalCase para nombrar las clases el cual es la primera letra de cada palabra en mayúscula.
    marca = "Samsung" # Estos son atributos fijos de la clase Celular, todos los objetos de esta clase tendrán estos atributos por defecto.
    modelo = "Galaxy S20"
    camara = "108 MP"
    
celular1 = Celular() # Se crea un objeto de la clase Celular.
print(celular1.marca) # Se accede al atributo marca del objeto celular1
print(celular1.modelo) # Se accede al atributo modelo del objeto celular1
print(celular1.camara) # Se accede al atributo camara del objeto celular1

# Una instancia es un objeto creado a partir de una clase. En este caso, celular1 es una instancia de la clase Celular. Cada vez que se crea un objeto de una clase, se dice que se está creando una instancia de esa clase. 
# Las instancias de una clase pueden tener atributos diferentes, por lo que se pueden crear varios objetos de la misma clase con atributos diferentes.
celular2 = Celular() # Se crea otro objeto de la clase Celular.
celular2.marca = "Apple" # Se cambia el atributo marca del objeto celular2
print(celular2.marca) # Se accede al atributo marca del objeto celular2
print(celular1.marca) # Se accede al atributo marca del objeto celular1

