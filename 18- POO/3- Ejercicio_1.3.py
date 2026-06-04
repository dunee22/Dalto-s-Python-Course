
class Mascota:
    def __init__(self, nombre, especie, energia=50):
        self.nombre = nombre
        self.especie = especie
        self.energia = energia
        
    def jugar(self):
        print(f"{self.nombre} esta jugando...")
        self.energia += 10

nombre = input("Ingrese el nombre de su mascota: ")
especie = input("Ingrese la especie de su mascota: ")

while True:  
    opcion = input("¿Desea ingresar la energía inicial de su mascota? (si/no): ").lower()  
    
    if opcion == "si":
        energia = int(input("Ingrese la energía inicial de su mascota (0-100): "))
        mascota1 = Mascota(nombre, especie, energia)
        break
    
    elif opcion == "no":
        mascota1 = Mascota(nombre, especie)
        break
    
    else:
        print("Opción no válida. Por favor, ingrese 'si' o 'no'.")

print(f"""
    DATOS DE LA MASCOTA: \n
    Nombre: {mascota1.nombre} \n
    Especie: {mascota1.especie} \n
    Energía: {mascota1.energia} \n
    """)

while True:
    jugar = input("Ingrese 'jugar' para que la mascota juegue o 'salir' para terminar: ").lower()
    
    if jugar == "jugar":
        mascota1.jugar()
        print(f"Energía actual de {mascota1.nombre}: {mascota1.energia}")
        
    elif jugar == "salir":
        break
    
    else:
        print("Opción no válida. Por favor, ingrese 'jugar' o 'salir'.")

