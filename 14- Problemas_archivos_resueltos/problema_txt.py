
# Tenemos 2 listas con nombre y apellido
#Tenemos que escribir los datos de forma optima con for

# 2 listas con nombre y apellido
nombres = ["Juan", "Maria", "Pedro", "Ana"]
apellidos = ["Perez", "Gomez", "Lopez", "Garcia"]

# Registrar esta informacion en el txt
with open("14- Problemas_archivos_resueltos\\datos.txt", "w") as arch:
    arch.writelines("Los nombres son: \n\n")
    [arch.writelines(f"Nombre: {n}\nApellido: {a}\n") for n, a in zip(nombres, apellidos)]
# Esta ultima linea de codigo se explica asi: el metodo writelines() se utiliza para escribir una lista de cadenas en un archivo. En este caso, estamos utilizando una lista por comprensión para generar las cadenas que queremos escribir en el archivo. La función zip() se utiliza para combinar las dos listas (nombres y apellidos) en una sola secuencia de tuplas, donde cada tupla contiene un nombre y un apellido correspondientes. Luego, para cada tupla (n, a) generada por zip(), se crea una cadena con el formato "Nombre: {n}\nApellido: {a}\n" y se escribe en el archivo utilizando writelines().
