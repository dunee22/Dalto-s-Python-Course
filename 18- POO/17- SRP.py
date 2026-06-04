
# Single Responsibility Principle (SRP)
# El principio de responsabilidad única establece que una clase debe tener una única razón para cambiar, es decir, debe tener una única responsabilidad. Esto significa que cada clase debe estar enfocada en una tarea específica y no debe mezclar diferentes responsabilidades.

# Clase encargada únicamente del combustible
class TanqueCombustible:
    def __init__(self, capacidad):
        # Capacidad máxima del tanque
        self.capacidad = capacidad

        # Combustible actual (inicia vacío)
        self.combustible = 0

    def llenar_tanque(self):
        # Llena el tanque al máximo
        self.combustible = self.capacidad
        print(f"Tanque lleno: {self.combustible} litros")


# Clase encargada únicamente del comportamiento del auto
class Auto:
    def __init__(self, marca, tanque):
        self.marca = marca

        # El auto recibe un objeto TanqueCombustible
        self.tanque = tanque

    def conducir(self):
        # Verifica si hay combustible antes de avanzar
        if self.tanque.combustible > 0:
            print(f"El {self.marca} está conduciendo.")
        else:
            print("No hay combustible para conducir.")


# Crear un tanque de 50 litros
tanque = TanqueCombustible(50)

# Crear un auto y asignarle el tanque
auto = Auto("Toyota", tanque)

# Intentar conducir sin gasolina
auto.conducir()

# Llenar el tanque
tanque.llenar_tanque()

# Intentar conducir nuevamente
auto.conducir()



# ¿Dónde está el SRP?

# TanqueCombustible

#   Guardar combustible.
#   Llenar combustible.

# Auto

#   Conducir.
#   Verificar si puede avanzar.

# Si mañana cambias la forma en que funciona el combustible, solo modificas TanqueCombustible. Si cambias cómo conduce el auto, solo modificas Auto.

# Esa separación es exactamente lo que busca el Single Responsibility Principle.