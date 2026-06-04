
# from abc import ABC, abstractmethod


# # Diccionario específico
# class DiccionarioEspanol:

#     def buscar_palabra(self, palabra):
#         # Aquí iría la lógica real de búsqueda
#         print(f"Buscando '{palabra}' en el diccionario español")
#         return True


# # Corrector ortográfico
# class CorrectorOrtografico:

#     def __init__(self):
#         # DEPENDENCIA DIRECTA
#         self.diccionario = DiccionarioEspanol()

#     def corregir(self, palabra):
#         return self.diccionario.buscar_palabra(palabra)


# corrector = CorrectorOrtografico()
# corrector.corregir("hola")

# ¿Cuál es el problema?

# Si mañana quieres:

# Diccionario inglés
# Diccionario francés
# Diccionario técnico

# tienes que modificar:

# class CorrectorOrtografico:

# Eso rompe el principio Open/Closed y también viola DIP.


from abc import ABC, abstractmethod


# Abstracción
class Diccionario(ABC):

    @abstractmethod
    def buscar_palabra(self, palabra):
        pass
    

class DiccionarioEspanol(Diccionario):

    def buscar_palabra(self, palabra):
        # Lógica de búsqueda en español
        print(f"Buscando '{palabra}' en español")
        return True


class DiccionarioIngles(Diccionario):

    def buscar_palabra(self, palabra):
        # Lógica de búsqueda en inglés
        print(f"Buscando '{palabra}' en inglés")
        return True


class CorrectorOrtografico:

    def __init__(self, diccionario):
        # Recibe cualquier objeto que cumpla la interfaz
        self.diccionario = diccionario

    def corregir(self, palabra):
        return self.diccionario.buscar_palabra(palabra)
    

diccionario = DiccionarioEspanol()

corrector = CorrectorOrtografico(diccionario)

corrector.corregir("hola")




# ¿Dónde está el DIP?

# El corrector ya no depende de:

# DiccionarioEspanol

# Ahora depende de:

# Diccionario

# (la abstracción)

# Antes:

# CorrectorOrtografico
#         ↓
# DiccionarioEspanol

# Ahora:

# CorrectorOrtografico
#         ↓
#     Diccionario
#       ↑     ↑
#  Español  Inglés
# Regla fácil para recordar

# Si dentro de tu clase ves algo así:

# self.algo = ClaseConcreta()

# como:

# self.diccionario = DiccionarioEspanol()

# es una señal de alerta.

# Muchas veces la solución es:

# def __init__(self, diccionario):
#     self.diccionario = diccionario

# y recibir la dependencia desde afuera.

# Resumen para tus apuntes
# Dependency Inversion Principle (DIP)
# Los módulos de alto nivel no deben depender de implementaciones concretas.
# Deben depender de abstracciones (interfaces o clases abstractas).
# En el ejemplo, CorrectorOrtografico no depende de DiccionarioEspanol.
# Depende de la abstracción Diccionario.
# Esto permite agregar nuevos diccionarios sin modificar el corrector.
# Hace el código más flexible, reutilizable y fácil de extender.
# Relación rápida entre OCP y DIP

# OCP:

# Puedo agregar un DiccionarioFrances sin modificar el corrector.

# DIP:

# El corrector depende de Diccionario, no de DiccionarioEspanol.

# Por eso estos dos principios suelen trabajar juntos.