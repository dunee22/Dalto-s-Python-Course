
import re

text = "Este es un ejemplo de una página web: https://www.example.com"

# Patrón:
# https?://        -> busca http:// o https://
# [a-zA-Z0-9.-]+   -> nombre del dominio
# \.               -> punto antes de la extensión
# [a-zA-Z]{2,}     -> extensión de mínimo 2 letras (.com, .org, .net, etc.)

pattern = r"https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

result = re.findall(pattern, text)

print(result)