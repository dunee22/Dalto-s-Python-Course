
class MiClase:
    def __init__(self, valor):
        self.__atributo_privado = valor  # Atributo privado

    def get_atributo_privado(self):
        return self.__atributo_privado  # Método getter para acceder al atributo privado

    def set_atributo_privado(self, valor):
        self.__atributo_privado = valor  # Método setter para modificar el atributo privado
        
objeto = MiClase("Valor inicial")
print(objeto.get_atributo_privado())  # Accede al atributo privado a través del getter

objeto.set_atributo_privado("Nuevo valor")  # Modifica el atributo privado
print(objeto.get_atributo_privado())  # Muestra el nuevo valor