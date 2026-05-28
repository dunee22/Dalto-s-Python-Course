
import re

# Detectando un número de México y ocultándolo
texto = "Hola Alex, mi número es: +52 442 348 5960"

# Patrón:
# \+52        -> código de país de México
# \s          -> un espacio
# \d{3}       -> primer bloque de 3 dígitos
# \s          -> un espacio
# \d{3}       -> segundo bloque de 3 dígitos
# \s          -> un espacio
# \d{4}       -> último bloque de 4 dígitos

pattern = r"\+52\s\d{3}\s\d{3}\s\d{4}"

reemplazo = re.sub(pattern, "(Número oculto)", texto)

print(reemplazo)