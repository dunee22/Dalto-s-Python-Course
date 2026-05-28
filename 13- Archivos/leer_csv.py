import csv

with open ("13- Archivos\\datos.csv") as archivo:
    reader = csv.reader(archivo)
    for fila in reader:
        print(fila)