
# Hacer un programa que nos de una secuencia de fibonacci hasta un numero que nosotros le demos

# Primer version sencilla:

# def fibonacci(limite):
#    a = 0
#    b = 1
#    while a <= limite:
#        print(a)
#        nuevo = a + b
#        a = b
#        b = nuevo
#        
#        
# fibonacci(50)


def fibonacci(limite):

    a = 0
    b = 1
    secuencia = []

    while a <= limite:

        secuencia.append(a)

        nuevo = a + b
        a = b
        b = nuevo

    return secuencia


limite = int(input("Ingrese el límite: "))

resultado = fibonacci(limite)

print("Secuencia Fibonacci:")
print(resultado)