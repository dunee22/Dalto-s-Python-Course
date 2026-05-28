
import re

email = "example@example.com"

# Patrón:
# [a-zA-Z0-9._%+-]+  -> nombre del correo (antes del @)
# @                  -> símbolo obligatorio @
# [a-zA-Z0-9.-]+     -> dominio
# \.                 -> punto antes de la extensión
# [a-zA-Z]{2,}       -> extensión de al menos 2 letras (com, org, net, etc.)

pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

result = re.match(pattern, email)

if result:
    print("Dirección de correo válida")
else:
    print("Dirección de correo inválida")