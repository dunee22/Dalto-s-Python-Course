

# Chatbot analizador de sentimientos
# En este proyecto, podrias desarrollar un chatbot en Python, que nos pida que le digamos algo y tome eso que le decimos, analice el sentimiento y nos responda cual es el sentimiento.
# Este proyecto te daria la oportunidad de trabajar con varios aspectos de la programacion orientada a objetos (POO), modulos, API, analisis de datos, etc.

# from textblob import TextBlob

# class AnalizadorDeSentimientos:
#     def analizar_sentimiento(self, texto):
#         analisis = TextBlob(texto)
#         if analisis.sentiment.polarity > 0:
#             return "Positivo"
#         elif analisis.sentiment.polarity < 0:
#             return "Negativo"
#         else:
#             return "Neutral"
    
# analizador = AnalizadorDeSentimientos()
# resultado = analizador.analizar_sentimiento("Me encanta este proyecto, es genial!")
# print(f"El sentimiento del texto es: {resultado}")

# Ejemplo sencillo sin usar librerias externas








# Importamos os para poder leer variables del sistema, como la API key
import os

# ABC y abstractmethod sirven para crear clases abstractas
# Esto ayuda a aplicar SOLID porque trabajamos con "contratos"
from abc import ABC, abstractmethod

# load_dotenv sirve para leer el archivo .env
from dotenv import load_dotenv

# OpenAI es la clase actual para conectarnos a la API de OpenAI
from openai import OpenAI


# Esta es una clase abstracta.
# Define QUÉ debe hacer un analizador de IA,
# pero no dice CÓMO lo hará.
class AnalizadorIA(ABC):

    # Cualquier clase hija debe tener este método
    @abstractmethod
    def obtener_polaridad(self, mensaje: str) -> float:
        pass


# Otra clase abstracta.
# Define que cualquier clasificador debe poder clasificar una polaridad.
class ClasificadorSentimiento(ABC):

    @abstractmethod
    def clasificar(self, polaridad: float) -> str:
        pass


# Esta clase sí usa OpenAI.
# Hereda de AnalizadorIA, por eso está obligada
# a implementar obtener_polaridad().
class AnalizadorOpenAI(AnalizadorIA):

    def __init__(self, modelo: str = "gpt-4o-mini"):
        # Carga las variables del archivo .env
        load_dotenv()

        # Crea el cliente de OpenAI usando la API key
        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )

        # Guarda el modelo que se va a usar
        self.modelo = modelo

        # Mensaje inicial que le da instrucciones a la IA
        self.mensajes = [
            {
                "role": "system",
                "content": """
                Eres un analizador de sentimientos.
                Responde únicamente con un número entre -1 y 1.
                -1 = negatividad máxima
                0 = neutral
                1 = positividad máxima
                No expliques nada.
                Solo responde con un número.
                """
            }
        ]

    # Este método recibe el texto del usuario
    # y regresa un número tipo float.
    def obtener_polaridad(self, mensaje: str) -> float:

        # Agregamos el mensaje del usuario al historial
        self.mensajes.append(
            {"role": "user", "content": mensaje}
        )

        # Enviamos el historial completo a OpenAI
        respuesta = self.client.chat.completions.create(
            model=self.modelo,
            messages=self.mensajes,
            max_tokens=5
        )

        # Extraemos el contenido de la respuesta
        contenido = respuesta.choices[0].message.content.strip()

        # Guardamos la respuesta de la IA en el historial
        self.mensajes.append(
            {"role": "assistant", "content": contenido}
        )

        # Convertimos la respuesta a float
        return float(contenido)


# Esta clase clasifica el número que nos dio la IA
# en una categoría entendible para humanos.
class ClasificadorBasico(ClasificadorSentimiento):

    def clasificar(self, polaridad: float) -> str:

        if polaridad > 0.9:
            return "\x1b[1;32mMuy positivo\x1b[0;37m"

        elif polaridad >= 0.4:
            return "\x1b[1;32mPositivo\x1b[0;37m"

        elif polaridad > 0.1:
            return "\x1b[1;32mAlgo positivo\x1b[0;37m"

        elif polaridad >= -0.1:
            return "\x1b[1;33mNeutral\x1b[0;37m"

        elif polaridad > -0.5:
            return "\x1b[1;31mAlgo negativo\x1b[0;37m"

        elif polaridad >= -0.8:
            return "\x1b[1;31mNegativo\x1b[0;37m"

        else:
            return "\x1b[1;31mMuy negativo\x1b[0;37m"


# Esta clase se encarga únicamente de interactuar con la consola.
# Pide datos, muestra resultados, muestra errores y despide al usuario.
class Consola:

    def pedir_mensaje(self) -> str:
        return input("\x1b[1;33mDime algo: \x1b[0;37m")

    def mostrar_resultado(self, polaridad: float, sentimiento: str):
        print(f"Polaridad: {polaridad}")
        print(f"El sentimiento del texto es: {sentimiento}")

    def mostrar_error(self, error: str):
        print(f"\x1b[1;31mError: {error}\x1b[0;37m")

    def despedir(self):
        print("Programa finalizado.")


# Esta es la clase principal.
# Coordina todo el programa.
class SentimentBot:

    def __init__(
        self,
        analizador: AnalizadorIA,
        clasificador: ClasificadorSentimiento,
        consola: Consola
    ):
        # Aquí recibe objetos ya creados.
        # Esto aplica DIP: depende de abstracciones, no de clases concretas.
        self.analizador = analizador
        self.clasificador = clasificador
        self.consola = consola

    def ejecutar(self):
        while True:
            mensaje = self.consola.pedir_mensaje()

            if mensaje.lower() == "salir":
                self.consola.despedir()
                break

            try:
                polaridad = self.analizador.obtener_polaridad(mensaje)
                sentimiento = self.clasificador.clasificar(polaridad)
                self.consola.mostrar_resultado(polaridad, sentimiento)

            except ValueError:
                self.consola.mostrar_error(
                    "La IA no devolvió un número válido."
                )

            except Exception as error:
                self.consola.mostrar_error(str(error))


# Esta parte solo se ejecuta si corres este archivo directamente.
if __name__ == "__main__":

    # Creamos los objetos concretos
    analizador = AnalizadorOpenAI()
    clasificador = ClasificadorBasico()
    consola = Consola()

    # Inyectamos esos objetos al bot
    bot = SentimentBot(
        analizador=analizador,
        clasificador=clasificador,
        consola=consola
    )

    # Iniciamos el programa
    bot.ejecutar()