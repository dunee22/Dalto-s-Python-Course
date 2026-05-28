# Creando mi propia excepcion personalizada
class MiExcepcion(Exception):
    def __init__(self, err):
        print(f"Impresionantii, cometiste el siguiente error: {err}")

# Lanzando mi propia excepcion
raise MiExcepcion("hahahahaha, que tontito") 

# Manejandola
try:
    raise MiExcepcion("hahahahaha, que tontito")
except:
    print("Como vas a cometer ese error?")

