
class Persona:
    def __init__(self, nombre, edad):
        self.__nombre = nombre
        self.__edad = edad

    @property # Decorador para definir un método como propiedad de la clase, lo que permite acceder a él como si fuera un atributo.
    def nombre(self):
        return self.__nombre

    @nombre.setter # Decorador para definir un método como setter de una propiedad, lo que permite modificar el valor de la propiedad de manera controlada. 
    def nombre(self, nuevo_nombre):
        self.__nombre = nuevo_nombre

    @nombre.deleter # Decorador para definir un método como deleter de una propiedad, lo que permite eliminar la propiedad de manera controlada.
    def nombre(self):
        del self.__nombre
        
persona = Persona("Juan", 30)
print(persona.nombre)  # Accede al nombre a través de la propiedad
persona.nombre = "Pedro"  # Modifica el nombre a través del setter
print(persona.nombre)  # Muestra el nuevo nombre
del persona.nombre  # Elimina el nombre a través del deleter
# Las propiedades en Python permiten controlar el acceso a los atributos de una clase de manera elegante y segura. Al usar decoradores como @property, @nombre.setter y @nombre.deleter, se pueden definir métodos que actúan como getters, setters y deleters para un atributo específico, lo que facilita la encapsulación y el control sobre cómo se accede y modifica ese atributo. Esto es especialmente útil para validar datos, realizar cálculos o ejecutar código adicional cada vez que se accede o modifica un atributo.