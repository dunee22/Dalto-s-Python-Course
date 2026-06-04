
class A:
    def hablar(self):
        print("Hola desde A")

class B(A):
    def hablar(self):
        print("Hola desde B")

class C(A):
    def hablar(self):
        print("Hola desde C")

class D(B,C): # Se le da prioridad a B como herencia ya que fue definida primero aqui
    def hablar(self):
        print("Hola desde D")

d = D()
d.hablar()
print(D.mro()) # Este nos dice directamente el MRO de x objeto

B.hablar(d) # Si quisieramos usar un metodo en especifico de alguna clase en nuestro objeto, se hace asi: la_clase.elmetodo(nuestroobjeto)

# Se le da prioridad a la clase desde donde llamamos al metodo con el mismo nombre,en este caso es D
# Si no esta ahi, sube un nivel, en este caso seria a B y C de los cuales heredo, y como B se puso primero como herencia, Python le da prioridad, si en ninguna de esas encuentra el metodo, se va un nivel mas arriba , en este caso a A.

# Por ejemplo, si B hereda de A y C heredara de F una clase F (en este ejemplo), la jerarquia seria, primero busca en B porque esta definida primero que C,  si no encuentra en B, se sigue a A ya que es la clase de la que B hereda, si no encontrara en A , ahi si se pasa a C que fue la segunda herencia de D y si no llegase a enconrar se sube un nivel y busca en F

