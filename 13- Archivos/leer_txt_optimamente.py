
# Abriendo el archivo con with open
with open("13- Archivos\\texto_del_tunas.txt", encoding="utf-8") as archivo:
    # Leer el contenido del archivo
    contenido = archivo.read()
    # Mostramos el contenido del archivo
    print(contenido)

# Al usar with open, el archivo se cierra automáticamente al salir del bloque de código, incluso si ocurre un error dentro del bloque.
# Esto nos sirve para no preocuparnos por cerrar el archivo, ya que se cierra automáticamente al salir del bloque with.