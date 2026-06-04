
# Liskov Substitution Principle (LSP)
# El principio de sustitución de Liskov establece que los objetos de una clase base deben poder ser reemplazados por objetos de sus clases hijas sin afectar el funcionamiento del programa. Esto significa que las clases hijas deben comportarse como sus clases base, manteniendo la misma interfaz y comportamiento.

# class Ave:
#     def volar(self):
#         print("Estoy volando")


# class Aguila(Ave):
#     pass


# class Pinguino(Ave):
#     def volar(self):
#         raise Exception("Los pingüinos no vuelan")

# def hacer_volar(ave):
#     ave.volar()

# hacer_volar(Aguila())     # Funciona
# hacer_volar(Pinguino())   # Error

# Aquí Pinguino rompe el comportamiento esperado de Ave.

# Por eso NO cumple LSP.


# Clase base para cualquier ave
class Ave:
    def __init__(self, nombre):
        self.nombre = nombre


# Clase para aves que sí vuelan
class AveVoladora(Ave):
    def volar(self):
        print(f"{self.nombre} está volando.")


# Clase para aves que NO vuelan
class AveNoVoladora(Ave):
    def caminar(self):
        print(f"{self.nombre} está caminando.")


# Función que trabaja con cualquier AveVoladora
def hacer_volar(ave):
    ave.volar()


# Crear objetos
aguila = AveVoladora("Águila")
golondrina = AveVoladora("Golondrina")

pinguino = AveNoVoladora("Pingüino")
avestruz = AveNoVoladora("Avestruz")


# Solo las aves voladoras usan esta función
hacer_volar(aguila)
hacer_volar(golondrina)

# Las aves no voladoras tienen su propio comportamiento
pinguino.caminar()
avestruz.caminar()


# Liskov Substitution Principle (LSP)
# Las clases hijas deben poder sustituir a su clase padre sin causar errores.
# Una subclase no debe eliminar o romper comportamientos esperados de la clase base.
# En este ejemplo, las aves que vuelan heredan de AveVoladora y las que no vuelan heredan de AveNoVoladora.
# Así evitamos situaciones incorrectas como un pingüino heredando un método volar() que no puede cumplir.

# Regla rápida para recordar:

# Si una clase hija necesita lanzar errores o comportarse de forma totalmente diferente a lo que promete la clase padre, probablemente estás violando LSP.

