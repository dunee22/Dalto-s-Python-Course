
class CuentaBancaria:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo
        
    def depositar(self):
        deposito = int(input("Favor de ingresar la cantidad a depositar a su cuenta: "))
        if deposito > 0:
            self.saldo += deposito
        else:
            print("Numero invalido")
        
    def retirar(self):
        monto_retiro = int(input("Favor de ingresar la cantidad a retirar: "))
        if monto_retiro <= 0:
            print("Numero invalido")
        elif self.saldo >= monto_retiro:
            self.saldo = self.saldo - monto_retiro   
        else:
            print("Saldo insuficiente :(")
            
    def mostrar_saldo(self):
        print(f"Su saldo es de: ${self.saldo} USD")

titular = input("Ingrese su nombre:").capitalize()
print(f"Bienvenid@ {titular}")
titular1 = CuentaBancaria(titular)


while True:
    print("----BancaNet----")
    print("1- Deposito")
    print("2- Retiro")
    print("3- Mostrar saldo")
    print("4- Salir")
    opcion = int(input("Ingrese la opcion deseada:"))
    if opcion == 1:
        titular1.depositar()
        
    elif opcion == 2:
        titular1.retirar()
        
    elif opcion == 3:
        titular1.mostrar_saldo()
        
    elif opcion == 4:
        print("BancaNet le desea un buen dia, adios.")
        break
    else:
        print("Opción no válida. Por favor, ingrese un numero entre 1-4")