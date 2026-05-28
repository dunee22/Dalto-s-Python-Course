
# Hoy falto el profesor de clases y los chicos se organizaron para hacer la suya propia. Uno de los alumnos va a ser el profesor y otro su asistente.
# Ejercicio A: Pedir la edad de los compañeros que vinieron hoy a clase y ordenar los datos de mayor a menor.
# Ejercicio B: El mayor es el profesor y el menor el asistente, quien es quien?

def obtener_compañeros(cantidad): 
    compañeros = []
    for i in range(cantidad):
        nombre = input("Ingrese el nombre del alumno: ")
        edad = int(input(" Ingrese la edad del compañero: "))
        compañero = (nombre,edad)
        compañeros.append(compañero) 
    return compañeros


compañeros = obtener_compañeros(3)
compañeros.sort(key=lambda compañero: compañero[1], reverse=True)
profesor = compañeros[0]
asistente = compañeros[-1]
print(f"El profesor es {profesor[0]} ya que su edad es {profesor[1]} y el asistente será: {asistente[0]} porque su edad es:  {asistente[1]}")


# Logica: Creas lista vacía
# 1- Metes tuplas (nombre, edad)
# 2- Devuelves la lista
# 3- La ordenas de mayor a menor
# 4- Tomas:
# compañeros[0] → el mayor → profesor
# compañeros[-1] → el menor → asistente