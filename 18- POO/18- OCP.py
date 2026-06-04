
# Open/Closed Principle (OCP)
# El principio de abierto/cerrado establece que las entidades de software deben estar abiertas para su extensión, pero cerradas para su modificación. Esto significa que debes poder agregar nuevas funcionalidades sin modificar el código existente. Esto se logra a través de la herencia, la composición o el uso de interfaces.

# Clase base (abstracta)
class Notificador:
    def __init__(self, usuario, mensaje):
        self.usuario = usuario
        self.mensaje = mensaje

    def notificar(self):
        raise NotImplementedError(
            "Las clases hijas deben implementar este método"
        )


# Notificación por Email
class NotificadorEmail(Notificador):
    def notificar(self):
        print(
            f"Enviando EMAIL a {self.usuario}: "
            f"{self.mensaje}"
        )


# Notificación por SMS
class NotificadorSMS(Notificador):
    def notificar(self):
        print(
            f"Enviando SMS a {self.usuario}: "
            f"{self.mensaje}"
        )


# Notificación por WhatsApp
class NotificadorWhatsApp(Notificador):
    def notificar(self):
        print(
            f"Enviando WHATSAPP a {self.usuario}: "
            f"{self.mensaje}"
        )


# Uso
email = NotificadorEmail(
    "alex@gmail.com",
    "Tu pedido fue enviado."
)

sms = NotificadorSMS(
    "4421234567",
    "Tu pedido fue enviado."
)

whatsapp = NotificadorWhatsApp(
    "4421234567",
    "Tu pedido fue enviado."
)

email.notificar()
sms.notificar()
whatsapp.notificar()

# ¿Dónde está el OCP? 
# Notificador es la clase base, y cada tipo de notificación es una clase hija que extiende su funcionalidad sin modificar el código existente. Si queremos agregar un nuevo tipo de notificación, simplemente creamos una nueva clase que herede de Notificador, sin necesidad de cambiar las clases existentes. 