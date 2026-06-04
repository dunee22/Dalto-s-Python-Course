
# Herencia simple: una clase base con una clase derivada
# Herencia jerarquica: una clase base con varias clases derivadas
# En este ejemplo, la clase Persona es la clase base, y las clases Empleado y Estudiante son clases derivadas que heredan los atributos y métodos de Persona, pero también tienen sus propios atributos y métodos específicos. Además, cada clase derivada sobrescribe el método presentarse para incluir información adicional relevante a su contexto.

class Persona:
    def __init__(self, nombre, edad, nacionalidad):
        self.nombre = nombre
        self.edad = edad
        self.nacionalidad = nacionalidad
        
    def presentarse(self):
        return f"Hola, mi nombre es {self.nombre}, tengo {self.edad} años y soy {self.nacionalidad}."

alex = Persona("Alex", 30, "mexicano")
print(alex.presentarse())


class Empleado(Persona):
    def __init__(self, nombre, edad, nacionalidad, puesto, salario): # Agregamos los nuevos atributos
        super().__init__(nombre, edad, nacionalidad) # Llamamos al constructor de la clase base para inicializar los atributos heredados
        self.puesto = puesto # Inicializamos el nuevo atributo
        self.salario = salario # Inicializamos el nuevo atributo
        
    def presentarse(self): # Sobrescribimos el método presentarse para incluir la información adicional del empleado
        return f"Hola, mi nombre es {self.nombre}, tengo {self.edad} años, soy {self.nacionalidad}, trabajo como {self.puesto} y tengo un salario de ${self.salario}."

maria = Empleado("Maria", 28, "colombiana", "ingeniera", 50000)
print(maria.presentarse())


class Estudiante(Persona):
    def __init__(self, nombre, edad, nacionalidad, carrera, promedio):
        super().__init__(nombre, edad, nacionalidad)
        self.carrera = carrera
        self.promedio = promedio
        
    def presentarse(self):
        return f"Hola, mi nombre es {self.nombre}, tengo {self.edad} años, soy {self.nacionalidad},estudio {self.carrera} y tengo un promedio de {self.promedio}."

juan = Estudiante("Juan", 22, "argentino", "medicina", 8.5)
print(juan.presentarse())