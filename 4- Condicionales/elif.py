
#con el condicional else if, podemos evaluar varias condiciones y ejecutar diferentes bloques de codigo dependiendo del resultado de cada condicion
#la estructura basica de un condicional else if es la siguiente:
# if condicion1:
#     bloque de codigo si la condicion1 es verdadera
# elif condicion2:
#     bloque de codigo si la condicion2 es verdadera
# else:
#     bloque de codigo si ninguna de las condiciones anteriores es verdadera
#podemos tener tantos bloques elif como necesitemos para evaluar diferentes condiciones


#Ejemplo 1: verificar ingreso mensual de una persona
ingreso_mensual = 400

if ingreso_mensual > 10000:  
    print("Estaras bien en cualquier parte del mundo.")
elif ingreso_mensual > 1000:
    print("Estaras bien en latinoamerica.")
elif ingreso_mensual > 500:
    print("Estaras bien en Venezuela.")
else:
    print("Tendras que trabajar duro para sobrevivir.")
    

#Ejemplo 2: verificar el estado de un semaforo
color_semaforo = "rojo"
if color_semaforo == "verde":
    print("Puedes cruzar la calle.")
elif color_semaforo == "amarillo":
    print("Debes prepararte para detenerte.")  
elif color_semaforo == "rojo":
    print("Debes detenerte.")
else:
    print("Color de semaforo no reconocido.")

#podemos anidar condicionales if-else dentro de otros condicionales para evaluar condiciones mas complejas

#Ejemplo 3: verificar el ingreso mensual y el gasto mensual de una persona
ingreso_mensual = 40000
gasto_mensual = 30200

if ingreso_mensual > 10000:
    if gasto_mensual < 5000:
        print("Tendras una buena calidad de vida.")
    else:
        print("Tendras que controlar tus gastos para mantener una buena calidad de vida.")
elif ingreso_mensual > 1000:
    if gasto_mensual < 500:
        print("Tendras una calidad de vida aceptable.")
    else:
        print("Tendras que controlar tus gastos para mantener una calidad de vida aceptable.")
elif ingreso_mensual > 500:
    if gasto_mensual < 200:
        print("Tendras una calidad de vida limitada.")
    else:
        print("Tendras que controlar tus gastos para mantener una calidad de vida limitada.")
else:
    print("Tendras que trabajar duro para sobrevivir.")
