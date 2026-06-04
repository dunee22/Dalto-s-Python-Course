
# Crea un sistema para una escuela. En este sistema, vamos a tener dos clases principales:
# Persona y Estudiante
# La clase Persona tendra los atributos de nombre y edad y un metodo que imprima el nombre y la edad de la persona.
# La clase Estudiante heredara de la clase Persona y tambien tendra un atributo adicional: grado y un metodo que imprima el grado del estudiante.
# Deberas utilizar super en el metodo de inicializacion (init) para reutilizar el codigo de la clase padre (Persona). Luego crea una instancia de la clase Estudiante e imprime sus atributos y utiliza sus metodos para asegurarte que todo funciona correctamente

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    
    def saludar(self):
        return f"Su nombre es: {self.nombre}, su edad es {self.edad}"
    
class Estudiante(Persona):
    def __init__(self, nombre, edad, grado):
        super().__init__(nombre, edad)
        self.grado = grado
        
    def saludo_con_grado(self):
        return f"{super().saludar()}, y va en {self.grado}° grado. "
    
alex = Estudiante("Alex", 22, 8)
print(alex.saludo_con_grado())
print(alex.saludar())

