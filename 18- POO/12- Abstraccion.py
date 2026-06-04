
class Auto():
    def __init__(self):
        self._estado = "apagado"  # Atributo protegido
    
    def encender(self):
        self._estado = "encendido"
        print("El auto está encendido.")
    
    def conducir(self):
        if self._estado == "apagado":
            self.encender()
        print("Conduciendo el auto...")
        
mi_auto = Auto()
mi_auto.conducir() 

# Este programa define una clase Auto con un atributo protegido _estado y dos métodos: encender() y conducir(). El método conducir() verifica el estado del auto y lo enciende si está apagado antes de permitir conducir. Esto demuestra el concepto de abstracción, ya que el usuario de la clase no necesita preocuparse por los detalles internos de cómo se maneja el estado del auto, sino que simplemente puede llamar al método conducir() para interactuar con el objeto.

