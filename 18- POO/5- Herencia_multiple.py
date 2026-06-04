
# Herencia Múltiple en Python
# La herencia múltiple es un concepto en programación orientada a objetos donde una clase puede heredar atributos y métodos de más de una clase base. Esto permite que una clase derivada combine funcionalidades de varias clases, lo que puede ser útil para modelar situaciones complejas.

class Persona:
    def __init__(self, nombre, edad, nacionalidad):
        self.nombre = nombre
        self.edad = edad
        self.nacionalidad = nacionalidad
        
    def presentarse(self):
        return f"Hola, mi nombre es {self.nombre}, tengo {self.edad} años y soy {self.nacionalidad}."
    

class Artista:
    def __init__(self,habilidad):
        self.habilidad = habilidad
        
    def mostrar_habilidad(self):
        return f"mi habilidad es {self.habilidad}"


class EmpleadoArtista(Persona,Artista): # La clase EmpleadoArtista hereda de ambas clases Persona y Artista
    def __init__(self, nombre, edad, nacionalidad, habilidad, sueldo, empresa): # El constructor de EmpleadoArtista recibe los parámetros necesarios para inicializar tanto los atributos de Persona como los de Artista, además de sus propios atributos sueldo y empresa.
        Persona.__init__(self, nombre, edad, nacionalidad) # Llamamos al constructor de Persona para inicializar los atributos heredados de Persona
        Artista.__init__(self, habilidad) # Llamamos al constructor de Artista para inicializar el atributo heredado de Artista
        self.sueldo = sueldo
        self.empresa = empresa
    def presentarse(self): # Sobrescribimos el método presentarse para incluir la información adicional del empleado artista
        return f"Hola, mi nombre es {self.nombre}, tengo {self.edad} años, soy {self.nacionalidad}, trabajo en {self.empresa} con un sueldo de ${self.sueldo} y {super().mostrar_habilidad()}." # Usamos super() para llamar al método mostrar_habilidad de la clase Artista y agregar esa información a la presentación del empleado artista. 

Alex = EmpleadoArtista("Alex", 30, "mexicano", "pintura", 50000, "Galería de Arte")
print(Alex.presentarse())

herencia = issubclass(EmpleadoArtista,Artista) # Con esto podemos ver si una clase es heredads de otra, devuelve true si asi es
instancia = isinstance(Alex,EmpleadoArtista) # Con esto podemos ver si es una instancia u objeto de una clase, devuelve true si asi es
print(herencia)
print(instancia)