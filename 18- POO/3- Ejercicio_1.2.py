
# Ejercicio 1.2: Crear una clase "Estudiante" con atributos como nombre, edad y grado. Agregar un método para mostrar un mensaje indicando que el estudiante está estudiando y que el usuario ingrese los datos del estudiante para crear una instancia de la clase y llamar al método.

class Estudiante:
    def __init__(self, nombre, edad, grado):
        self.nombre = nombre
        self.edad = edad
        self.grado = grado
    
    def estudiar(self):
        print(f"Estudiando...")

nombre = input("Ingrese su nombre: ")
edad = int(input("Ingrese su edad: "))
grado = input("Ingrese su grado: ")

estudiante1 = Estudiante(nombre, edad, grado)

print(f"""
    DATOS DEL ESTUDIANTE: \n
    Nombre: {estudiante1.nombre} \n
    Edad: {estudiante1.edad} \n
    Grado: {estudiante1.grado}° \n
    """)

while True:
    estudiar = input("Ingrese 'estudiar' para que el estudiante estudie o 'salir' para terminar: ")
    if estudiar.lower() == "estudiar":
        estudiante1.estudiar()
    elif estudiar.lower() == "salir":
        break