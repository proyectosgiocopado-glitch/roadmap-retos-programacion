


class Programer:


    apellidos: str = None

    def __init__ (self, name: str, age: int, lenguajes : list) -> None:
        self.name = name
        self.age = age
        self.lenguajes = lenguajes

    def print(self):
        print(f'Nombre: {self.name} / Apellidos {self.apellidos} /Edad{self.age} / Lenguajes {self.lenguajes}')

    def saludar(self):
        print('Hola amiguito como estas')


gio = Programer('Giovanni', 20, ['Español','Python'])

gio.saludar()

gio.apellidos = 'lopez Copado'

gio.print()


''' 
 * DIFICULTAD EXTRA (opcional):
 * Implementa dos clases que representen las estructuras de Pila y Cola (estudiadas
 * en el ejercicio número 7 de la ruta de estudio)
 * - Deben poder inicializarse y disponer de operaciones para añadir, eliminar,
 *   retornar el número de elementos e imprimir todo su contenido.
 '''

class Pila:
    
    def __init__ (self, estructura : list):
        self.estructura = estructura

    def agregar(self,dato):
        self.estructura.append(dato)
        print(self.estructura)

    def eliminar(self):
        self.estructura.pop()
        print(self.estructura)

    def num_elementos(self):
        print(len(self.estructura))

    def imprimir(self):
        print(self.estructura)


datos = Pila([1,2,3])

datos.agregar(4)


class Cola:

    def __init__ (self, estructura : list):
        self.estructura = estructura


    def agregar(self,dato):
        self.estructura.append(dato)
        print(self.estructura)

    def eliminar(self):
        self.estructura.pop(0)
        print(self.estructura)
    
    def num_elementos(self):
        print(len(self.estructura))

    def imprimir(self):
        print(self.estructura)


cola = Cola([1,2,3])

cola.imprimir()
