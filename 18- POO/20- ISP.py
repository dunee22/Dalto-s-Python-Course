
# Interface Segregation Principle (ISP)
# El principio de segregación de interfaces establece que los clientes no deben depender de interfaces que no utilizan. Esto significa que es mejor tener varias interfaces pequeñas y específicas en lugar de una sola interfaz grande y general.

# from abc import ABC, abstractmethod


# # Interfaz grande / demasiado general
# class Trabajador(ABC):

#     @abstractmethod
#     def comer(self):
#         pass

#     @abstractmethod
#     def trabajar(self):
#         pass

#     @abstractmethod
#     def dormir(self):
#         pass


# # Humano sí puede cumplir con los 3 métodos
# class Humano(Trabajador):

#     def comer(self):
#         print("El humano está comiendo.")

#     def trabajar(self):
#         print("El humano está trabajando.")

#     def dormir(self):
#         print("El humano está durmiendo.")


# # Robot se ve obligado a implementar métodos que no necesita
# class Robot(Trabajador):

#     def comer(self):
#         raise NotImplementedError("Un robot no come.")

#     def trabajar(self):
#         print("El robot está trabajando.")

#     def dormir(self):
#         raise NotImplementedError("Un robot no duerme.")


# ¿Cuál es el problema?

# Robot hereda de Trabajador, pero Trabajador obliga a tener:

# comer()
# trabajar()
# dormir()

# El robot solo necesita:

# trabajar()

# Entonces termina teniendo métodos falsos o inútiles como comer() y dormir().

# Eso viola ISP.


from abc import ABC, abstractmethod


# Interfaz para quien puede comer
class PuedeComer(ABC):

    @abstractmethod
    def comer(self):
        pass


# Interfaz para quien puede trabajar
class PuedeTrabajar(ABC):

    @abstractmethod
    def trabajar(self):
        pass


# Interfaz para quien puede dormir
class PuedeDormir(ABC):

    @abstractmethod
    def dormir(self):
        pass


# Humano necesita las 3 interfaces
class Humano(PuedeComer, PuedeTrabajar, PuedeDormir):

    def comer(self):
        print("El humano está comiendo.")

    def trabajar(self):
        print("El humano está trabajando.")

    def dormir(self):
        print("El humano está durmiendo.")


# Robot solo necesita la interfaz de trabajar
class Robot(PuedeTrabajar):

    def trabajar(self):
        print("El robot está trabajando.")


# Uso
humano = Humano()
robot = Robot()

humano.comer()
humano.trabajar()
humano.dormir()

robot.trabajar()


