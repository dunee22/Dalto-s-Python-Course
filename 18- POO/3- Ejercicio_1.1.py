
# Ejercicio 1.1: Crear una clase "Estudiante" con atributos como nombre, edad y grado. Agregar un método para mostrar un mensaje indicando que el estudiante está estudiando.

class Estudiante:
    def __init__(self, nombre, edad, grado):
        self.nombre = nombre
        self.edad = edad
        self.grado = grado
    
    def estudiar(self):
        print(f"El estudiante {self.nombre} esta estudiando")

estudiante1 = Estudiante("Alex", 22, "Universidad")

estudiante1.estudiar()