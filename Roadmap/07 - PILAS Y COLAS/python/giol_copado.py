

# Pilas y Colas 

# Pilas (Lifo) Last In First Out / Ultimas en entrar Primeras en salir
# como apilar libros

pila = []

pila.append('1')
pila.append('2')
pila.append('3')

print(pila)

pila.pop()

print(pila)


# Como la cola de una tienda

cola = []

cola.append('1')
cola.append('2')
cola.append('3')

print(cola)

cola.pop(0)

print(cola)

""" 
 * DIFICULTAD EXTRA (opcional):
 * - Utilizando la implementación de pila y cadenas de texto, simula el mecanismo adelante/atrás
 *   de un navegador web. Crea un programa en el que puedas navegar a una página o indicarle
 *   que te quieres desplazar adelante o atrás, mostrando en cada caso el nombre de la web.
 *   Las palabras "adelante", "atrás" desencadenan esta acción, el resto se interpreta como
 *   el nombre de una nueva web.
 * - Utilizando la implementación de cola y cadenas de texto, simula el mecanismo de una
 *   impresora compartida que recibe documentos y los imprime cuando así se le indica.
 *   La palabra "imprimir" imprime un elemento de la cola, el resto de palabras se
 *   interpretan como nombres de documentos.
 */
```"""

impresora = ['primera Hoja','segunda hoja','tercera hoja','cuarta hoja','quinta hoja']


def impresion(cola : list):
    
    print('''  
    MENU DE OPCIONES

1 Agregar a la cola de impresion
2 Imprimir
''')
    opcion = input('Seleccione 1(agregar Documento) 2(imprimir):')
    while opcion != '':
    
        if opcion == '1':
            documento = input('Nombre del Documento: ')
            impresora.append(documento)
            print('Cola de Impresion: ', impresora)
            opcion = input('Seleccione 1(agregar Documento) 2(imprimir):')
        
        elif opcion == '2':
            print(f'imprimiendo Documento {impresora[0]}')
            impresora.pop(0)
            print('Cola de Impresion: ', impresora)
            opcion = input('Seleccione 1(agregar Documento) 2(imprimir):')
        else:
            print('Seleccione alguna opcion Valida')
            opcion = input('Seleccione 1(agregar Documento) 2(imprimir):')



paginas = ['Pagina 1','Pagina 2','Pagina 3']


def web(pagianas : list):
    opcion = input('adelante -> 1 / Atras ->2')

#adelante
    while opcion != '':
        if opcion == '1':
            paginas.append(paginas[0])
            paginas.pop(0)
            print(paginas[0])
            opcion = input('adelante -> 1 / Atras ->2')

        else:
            paginas.insert(0,paginas[-1])
            paginas.pop(-1)
            print(paginas[0])
            opcion = input('adelante -> 1 / Atras ->2')
web(paginas)