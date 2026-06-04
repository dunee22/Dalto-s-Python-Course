# Ejercicio Herencia multiple y MRO:
# Imagina que estas modelando animales en un zoologico. Crear 3 clases: "Animal, "Mamifero" y "Ave".
# La clase "Animal" debe tener un metodo llamado comer.
# La clase "Mamifero" debe tener un metodo llamado "amamantar"
# La clase "Ave" debe tener un metodo llamado "Volar"
# Despues crear una clase "Murcielago" que herede de "Mamifero" y "Ave", en ese orden y por lo tanto debe ser capaz de amamantar y volar, ademas de comer.
# Finalmente juega con el orden de herencia de la clase "Murcielago" y observa como cambia el MRO y el comportamiento de los metodos al usar super()

class Animal:
    def comer(self):
        print("comiendo...")

class Mamifero(Animal):
    def amamantar(self):
        print("amamantando...")

class Ave(Animal):
    def volar(self):
        print("volando..")

class Murcielago(Mamifero, Ave):
    pass

# Prueba
batman = Murcielago()
batman.comer()
batman.amamantar()
batman.volar()

print("\nMRO (Method Resolution Order):")
print(Murcielago.mro())
    