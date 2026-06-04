
# Polimorfismo

class Animal():
    def sonido(self):
        pass
    
class Perro(Animal):
    def sonido(self):
        return "Guau"

class Gato(Animal):
    def sonido(self):
        return "Miau"

def hacer_sonido(animal):
    print(animal.sonido())

perro = Perro()
gato = Gato()

hacer_sonido(perro) # Guau
hacer_sonido(gato) # Miau

# El polimorfismo permite que diferentes clases puedan ser tratadas de la misma manera a través de una interfaz común, lo que facilita la reutilización del código y la flexibilidad en el diseño de programas. En este ejemplo, tanto el perro como el gato pueden ser tratados como animales y se puede llamar a su método de sonido sin preocuparse por la clase específica a la que pertenecen.
# En el ejemplo anterior, la función hacer_sonido() puede aceptar cualquier objeto que tenga un método sonido(), lo que permite que diferentes tipos de animales puedan ser tratados de la misma manera. Esto es una característica fundamental del polimorfismo en la programación orientada a objetos.
# Esto se explica de forma sencilla como la capacidad de un objeto de tomar muchas formas diferentes, lo que permite que diferentes clases puedan ser tratadas de la misma manera a través de una interfaz común.
