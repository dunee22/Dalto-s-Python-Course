# Creando funcion que sume numeros
def sumar_dos():
    # Iniciando un bucle
    while True:
        # Pidiendo numeros
        a = (input("Ingrese el primer número: "))
        b = (input("Ingrese el segundo número: "))
        # Intentando convertir los numeros a enteros y sumarlos
        try:
            resultado = int(a) + int(b)
        # Si lanza una excepcion, se muestra un mensaje de error y se vuelve a pedir los numeros
        except Exception as e:
            print("Error: Por favor, ingrese solo números enteros.")
            print(f"ERROR: {type(e).__name__}") # Muestra el tipo de error
            print(f"ERROR: {e}") # Muestra el mensaje de error específico
        # Si todo sale bien, se rompe el bucle y se devuelve el resultado
        else:
            break
        finally:
            print("Manejo de excepciones completado.")
    return resultado

print("El resultado de la suma es:", sumar_dos()) 
