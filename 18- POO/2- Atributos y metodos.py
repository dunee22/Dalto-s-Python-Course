
class Celular:
    def __init__(self, marca, modelo, camara): 
        self.marca = marca # El atributo marca se asigna al objeto que se está creando.
        self.modelo = modelo # El atributo modelo se asigna al objeto que se está creando.
        self.camara = camara # El atributo camara se asigna al objeto que se está creando.
    def llamar(self):
        print(f"Estas llamando desde un: {self.modelo}")
    def cortar(self):
        print(f"Estas cortando la llamada desde tu: {self.modelo}")

# Las funciones dentro de una clase se llaman métodos. En este caso, llamar y cortar son métodos de la clase Celular. Estos métodos pueden ser llamados por los objetos de la clase Celular para realizar acciones específicas. Por ejemplo, el método llamar puede ser utilizado para simular una llamada telefónica desde el celular, mientras que el método cortar puede ser utilizado para simular el corte de una llamada telefónica desde el celular.
# El método __init__ es un método especial que se llama automáticamente cuando se crea un objeto de la clase. Este método se utiliza para inicializar los atributos del objeto. En este caso, el método __init__ recibe tres parámetros: marca, modelo y camara, que se utilizan para asignar valores a los atributos del objeto. El primer parámetro del método __init__ es self, que es una referencia al objeto que se está creando. El nombre self es una convención en Python, pero se podría utilizar cualquier otro nombre. Sin embargo, es importante utilizar self para mantener la claridad del código y seguir las buenas prácticas de programación.

celular1 = Celular("Samsung", "S23", "48MP")
celular2 = Celular("Apple", "Iphone 15 Pro", "96MP")
# Se crean dos objetos de la clase Celular, cada uno con atributos diferentes. Al crear un objeto de la clase Celular, se llama al método __init__ y se pasan los valores correspondientes para cada atributo.

print(celular1.marca) # Se accede al atributo marca del objeto celular1
celular1.llamar() # Se llama al método llamar del objeto celular1
celular1.cortar() # Se llama al método cortar del objeto celular1