
with open("13- Archivos\\texto_del_tunas.txt","w", encoding="utf-8") as archivo:
    # Sobrescribimos el contenido del archivo
    #archivo.write("Este es el nuevo contenido del archivo.\n")
    
    # Agregando 2 lineas con writelines
    archivo.writelines(["Esta es la primera linea agregada.\n", "Esta es la segunda linea agregada.\n"])
    
    # Agregando otras 2 lineas con writelines
    archivo.writelines(["Esta es la tercera linea agregada.\n", "Esta es la cuarta linea agregada.\n"])
    
    # con la w siempre sobrescribimos el contenido del archivo, por lo que si queremos agregar contenido sin sobrescribir, debemos usar el modo "a" (append) en lugar de "w" (write).