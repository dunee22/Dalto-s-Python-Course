
def decorador(funcion):
    def funcion_modificada():
        print("Antes de la función")
        funcion()
        print("Después de la función")
    return funcion_modificada

# def saludar():
#     print("¡Hola!")
    
# saludo_decorado = decorador(saludar)
# saludo_decorado()  
# Esto ejecutará la función decorada, mostrando el mensaje antes y después del saludo.
# Esto crea una variable que se convierte en una funcion decorada, lo que permite ejecutar el código adicional antes y después de la función original sin modificar su código. En este caso, se muestra un mensaje antes y después de llamar a la función saludar().
# Los decoradores son una herramienta poderosa en Python que permiten modificar el comportamiento de una función sin cambiar su código. Son especialmente útiles para agregar funcionalidades como logging, validación, o manejo de errores de manera elegante y reutilizable.

@decorador
def saludar():
    print("¡Hola!")
saludar()
# Al usar el símbolo @ seguido del nombre del decorador antes de la definición de la función, se aplica el decorador de manera más concisa y legible. En este caso, la función saludar() se ejecutará con el comportamiento adicional definido en el decorador, mostrando los mensajes antes y después del saludo.
