
# Promedio de duracion de los cursos
otros_cursos_min = 2.5
otros_cursos_max = 7
otros_cursos_promedio = 4
curso_dalto = 1.5

# Duracion crudos
crudo_promedio = 5
crudo_dalto = 3.5

#Calculando el porcentaje de espacio vacio removido
tiempo_vacio_promedio = 100 - otros_cursos_promedio * 1000 // crudo_promedio / 10 
tiempo_vacio_dalto = 100 - curso_dalto * 1000 // crudo_dalto / 10

# Diferencias de duracion (Ejercicio A)
diferencia_con_min = 100 - (curso_dalto / otros_cursos_min * 100) # Devuelve 40.0
diferencia_con_max = 100 - (curso_dalto * 1000 // otros_cursos_max / 10) # Devuelve 78.6
diferencia_con_prom = 100 - (curso_dalto / otros_cursos_promedio * 100) # Devuelve 62.5

print("--------------" )
print("El curso de dalto dura: ")
print(f" - un {diferencia_con_min}% menos que el mas rapido")
print(f" - un {diferencia_con_max}% menos que el mas lento")
print(f" - un {diferencia_con_prom}% menos que el promedio")
print("--------------" )

# Diferencia de espacios vacios que se remueven (Ejercicio B)
print(f"Un curso promedio elimina un {tiempo_vacio_promedio}% de tiempo vacio")
print(f"El curso de dalto elimina un {tiempo_vacio_dalto}% de tiempo vacio")
print("--------------" )

# Mostrando diferencias si los cursos duraran 10 horas
print(f"Ver 10 horas de este curso equivale a ver {otros_cursos_promedio *100 // curso_dalto / 10} horas de un curso promedio")
print(f"Ver 10 horas de otros cursos equivale a ver {curso_dalto *100 // otros_cursos_promedio / 10} horas de este curso")
print("--------------" )

