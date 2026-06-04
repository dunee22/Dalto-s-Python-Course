
class Persona:
    def _init_(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def _str_(self):
        return f'Persona(nombre={self.nombre}, edad={self.edad})'

    def _repr_(self):
        return f'Persona("{self.nombre}", {self.edad})'

    def _add_(self, otro):
        nuevo_valor = self.edad + otro.edad
        return Persona(self.nombre + otro.nombre, nuevo_valor)


dalto = Persona("Lucas", 21)
pedro = Persona("Pedro", 30)

nueva_persona = dalto + pedro
print(nueva_persona)  # Esto llamará al método __str__ para mostrar la representación legible de la nueva persona
print(repr(nueva_persona))  # Esto llamará al método __repr__ para mostrar la representación oficial de la nueva persona



# __init__ 
# # Es un método especial en Python que se llama automáticamente cuando se crea una nueva instancia de una clase. Se utiliza para inicializar los atributos del objeto con valores específicos. El método __init__ es el constructor de la clase y permite establecer el estado inicial del objeto.

# __str__ 
# # Es un método especial que se utiliza para definir la representación en forma de cadena de un objeto. Cuando se llama a str() o se imprime un objeto, Python utiliza el método __str__ para obtener una representación legible del objeto. Esto es útil para proporcionar información útil sobre el objeto cuando se muestra en la consola o se convierte a una cadena.

# __repr__ 
# # Es otro método especial que se utiliza para definir la representación oficial de un objeto en forma de cadena. A diferencia de __str__, que se enfoca en proporcionar una representación legible para los usuarios, __repr__ está diseñado para proporcionar una representación más detallada y precisa del objeto, que a menudo incluye información sobre su tipo y estado. El objetivo de __repr__ es ser una representación que pueda ser utilizada para recrear el objeto, mientras que __str__ se centra en la legibilidad para los usuarios.

# __add__
# # Es un método especial que se utiliza para definir el comportamiento de la operación de suma (+) entre objetos de una clase. Al implementar el método __add__, puedes especificar cómo se deben combinar dos objetos de la clase cuando se utiliza el operador +. Esto permite que los objetos de la clase puedan ser sumados de una manera personalizada, dependiendo de la lógica que definas en el método __add__. En el ejemplo proporcionado, el método __add__ combina los nombres y suma las edades de dos objetos Persona para crear un nuevo objeto Persona con esos valores combinados.

# ==========================================================
# MÉTODOS ESPECIALES (DUNDER METHODS) EN PYTHON
# ==========================================================

# ARITMÉTICOS
# __add__(self, other): Sobrecarga del operador de suma (+)
# __sub__(self, other): Sobrecarga del operador de resta (-)
# __mul__(self, other): Sobrecarga del operador de multiplicación (*)
# __truediv__(self, other): Sobrecarga del operador de división (/)
# __mod__(self, other): Sobrecarga del operador de módulo (%)
# __pow__(self, other): Sobrecarga del operador de exponenciación (**)

# COMPARACIÓN
# __eq__(self, other): Sobrecarga del operador de igualdad (==)
# __ne__(self, other): Sobrecarga del operador de desigualdad (!=)
# __lt__(self, other): Sobrecarga del operador menor que (<)
# __gt__(self, other): Sobrecarga del operador mayor que (>)
# __le__(self, other): Sobrecarga del operador menor o igual que (<=)
# __ge__(self, other): Sobrecarga del operador mayor o igual que (>=)

# ASIGNACIÓN
# __iadd__(self, other): Sobrecarga del operador de suma en asignación (+=)
# __isub__(self, other): Sobrecarga del operador de resta en asignación (-=)
# __imul__(self, other): Sobrecarga del operador de multiplicación en asignación (*=)
# __itruediv__(self, other): Sobrecarga del operador de división en asignación (/=)
# __imod__(self, other): Sobrecarga del operador de módulo en asignación (%=)
# __ipow__(self, other): Sobrecarga del operador de exponenciación en asignación (**=)

# OTROS
# __str__(self): Sobrecarga de str(). Devuelve una representación legible del objeto.
# __repr__(self): Devuelve una representación técnica del objeto.
# __len__(self): Sobrecarga de len(). Devuelve la longitud del objeto.
# __getitem__(self, index): Permite acceder a elementos mediante índices ([]).
# ==========================================================



