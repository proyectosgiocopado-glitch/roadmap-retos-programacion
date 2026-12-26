


class Animal:
    def __init__(self, nombre: str,categoria: str):
        self.nombre = nombre
        self.categoria = categoria

    def sonido(self):
        return(self.nombre)


class Perro(Animal):
    def __init__(self, nombre: str, categoria: str, familia: str):
        super().__init__(nombre,categoria)
        self.familia = familia
    
    def sonido(self) -> str:
        base = super().sonido()
        return(f'{base} es un {self.familia} y hace Guau')


class Gato(Animal):
    def __init__(self, nombre: str, categoria: str, familia: str):
            super().__init__(nombre,categoria)
            self.familia = familia
    
    def sonido(self) -> str:
        base = super().sonido()
        return(f'{base} es un {self.familia} y hace miau')


perro = Perro('Laisa', 'Mamifero','canino')

gato = Gato('michi','mamifero', 'pantera')
animal = Animal('pinguino','oviparo')
print(gato.sonido())



"""
DIFICULTAD EXTRA (opcional):
 * Implementa la jerarquía de una empresa de desarrollo formada por Empleados que
 * pueden ser Gerentes, Gerentes de Proyectos o Programadores.
 * Cada empleado tiene un identificador y un nombre.
 * Dependiendo de su labor, tienen propiedades y funciones exclusivas de su
 * actividad, y almacenan los empleados a su cargo.

 """




class Trabajador:

    def __init__(self, nombre: str, año: int):
        self.nombre = nombre
        self.año = año
    

    def identificarse(self) -> str:
        return(f'Cada Trabajador tiene su propio Id')

        
    
class Gerente(Trabajador):
        
    def __init__(self, nombre: str, año: int, funcion: str, empleados: list):
        super().__init__(nombre, año)
        self.funcion = funcion
        self.empleados = empleados

    def identificarse(self) -> str:
        return(f'Mi nombre es {self.nombre} y mi Id es Gege{self.nombre[0:3]}{str(self.año)[2:5]}')
    
    def revisar(self) -> str:
        return(f'llama a todos sus empleados para ver avances. Empleados:{self.empleados}' )


class Gerente_Proyecto(Trabajador):

    def __init__( self,nombre: str, año: int, funcion: str, empleados : list):
        super().__init__(nombre, año)
        self.funcion = funcion
        self.empleados = empleados

    def identificarse(self) -> str:
        return(f'Mi nombre es {self.nombre} y mi Id es Gepo{self.nombre[0:3]}{str(self.año)[2:5]}')

    def ordenar(self) -> str:
            return(f'Tiene presion del patron y ordena a {self.empleados} a trabajar mas duro' )


class Programador(Trabajador):
    
    def __init__(self, nombre: str, año: int, habilidad: str):
        super().__init__(nombre, año)
        self.habilidad = habilidad
    
    def identificarse(self) -> str:
        return(f'Mi nombre es {self.nombre} y mi Id es Prog{self.nombre[0:3]}{str(self.año)[2:5]}')

    def programa(self) -> str:
            return(f'Solo puede trabajar mas duro :(' )



gio = Gerente('Giovanni',2006,'encargado de todos los proyectos',['tut,reg'])
cesar = Programador('Cesar',2005,'Programar mejor que nadie')

print(gio.revisar())
print(cesar.programa())