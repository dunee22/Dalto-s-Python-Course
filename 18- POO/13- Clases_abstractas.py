
# Las clases abstractas son una especie de plantilla o receta para otras clases. No se pueden instanciar directamente, pero pueden definir métodos que deben ser implementados por las clases que heredan de ellas. Esto es útil para garantizar que ciertas funcionalidades estén presentes en todas las clases derivadas.

from abc import ABC, abstractmethod

class Persona(ABC):
    @abstractmethod
    def __init__(self, nombre, edad, genero, actividad):
        self.nombre = nombre
        self.edad = edad
        self.genero = genero
        self.actividad = actividad
        
    @abstractmethod
    def hacer_actividad(self):
        pass
    
    def presentarse(self):
        print(f"Hola, soy {self.nombre} y tengo {self.edad} años.")

class Estudiante(Persona):
    def __init__(self, nombre, edad, genero, actividad):
        super().__init__(nombre, edad, genero, actividad)
        
        
    def hacer_actividad(self):
        print(f"Estoy estudiando: {self.actividad}.")
    
class Trabajador(Persona):
    def __init__(self, nombre, edad, genero, actividad):
        super().__init__(nombre, edad, genero, actividad)
        
    def hacer_actividad(self):
        print(f"Estoy trabajando actualmente en el rubro de:  {self.actividad}.")
        
# En este ejemplo, la clase Persona es una clase abstracta que define un método abstracto hacer_actividad(). Las clases Estudiante y Trabajador heredan de Persona e implementan el método hacer_actividad() de manera específica para cada tipo de persona. Esto permite que ambas clases tengan una estructura común definida por la clase abstracta, pero con comportamientos específicos según su rol.
# Al intentar instanciar la clase Persona directamente, se generará un error, ya que es una clase abstracta. Sin embargo, se pueden crear instancias de Estudiante y Trabajador sin problemas, y ambos tendrán el método hacer_actividad() implementado según su contexto.
