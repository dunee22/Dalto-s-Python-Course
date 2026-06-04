

class Circuito:

    def __init__(self, voltaje, corriente):
        self.voltaje = voltaje
        self.corriente = corriente

    def resistencia(self):
        return self.voltaje / self.corriente

    def capacitancia(self):
        return self.voltaje / (self.corriente * 2 * 3.14159265359)


# Crear un objeto (un circuito)
c = Circuito(20, 9)

# Calcular valores
r = c.resistencia()
cap = c.capacitancia()

print(f"La resistencia es {r} ohms y la capacitancia es {cap} F.")