# Si el modulo se encuentra en una carpeta en la misma ruta
#import funciones_buenas.saludar

#print(funciones_buenas.saludar.saludo("Dunee"))


# Si el modulo se encuentra en una carpeta en la ruta del sistema
import sys
sys.path.append("C:/Users/dunee/Desktop/Curso Python Dalto/funciones_buenas")

import saludar as modulo_saludar
print(modulo_saludar.saludo("Alex"))