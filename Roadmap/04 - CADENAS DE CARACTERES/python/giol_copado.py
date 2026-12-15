"""
Cadenas de Texto
"""

cadena1 = 'hola '
cadena2 = 'mundo'

# Concatenacion
print(cadena1 + cadena2)

# Repeticion
print(cadena1 * 3) 

# indexacion 
print(cadena1[0])  # Devuelve el caractere que se encuentra en la posicion Indicada

#longitud 
print(len(cadena1)) # Devuelve la Cantidad de Caracteres que tiene la Cadena

# slicing (porcionamiento)

print(cadena1[0:2])  # Devuelve los caracteres que se encuetran entre las posicions indicadas, sin incluir la posicion final

# busqueda

print ('a' in cadena1) # devuelve True si encuentra la letra 'a' en la cadena1 por lo contrario devuelve False si no 

print (cadena1.find('a')) # devuelve la posicion de la letra 'a' en la cadena1, si no la encuentra devuelve -1

# busqueda al inicio y al final de la cadena
print(cadena1.startswith('h')) # devuelve True si la cadena empieza con 'h'
print(cadena1.endswith('a')) # devuelve True si la cadena termina con 'a'

# busqueda de ocurrencias
print(cadena1.count('a')) # devuelve la cantidad de veces que aparece la letra 'a' en la cadena1


# remplazo

print(cadena1.replace('h', 'HH'))

# cree la funcion remplazar para remplazar al metodo replace por los hahas Lol
def remplazar(cadena, letra_a_remplazar, letra_nueva):
    for i in range(len(cadena)):
        if cadena[i] == letra_a_remplazar:
            cadena = cadena[:i] + letra_nueva + cadena[i+1:]
    print(cadena)

remplazar(cadena1, 'h', 'HH')


# Division de cadenas

print(cadena1.split('l')) # devuelve una lista con las palabras separadas por el 'l' sin incluir el 'l' en la lista


# Mayusculas, minusculas y letras en mayusculas

print(cadena1.upper()) # devuelve la cadena en mayusculas
print(cadena1.lower()) # devuelve la cadena en minusculas       
print((cadena1+ cadena2).capitalize()) # devuelve la cadena con la primera letra en mayuscula y el resto en minusculas
print((cadena1 + cadena2).title()) # devuelve la cadena con la primera letra de cada palabra en mayuscula y el resto en minusculas

# Eliminacion de espacios en blanco
Cadena_con_espacios = '       Hola      Mundo     '
print(Cadena_con_espacios.strip()) # devuelve la cadena sin espacios en blanco solo al principio y al final

# Formateo de cadenas
nombre = 'Juan'
edad = 30
print('Mi nombre es {} y tengo {} años'.format(nombre, edad)) # devuelve la cadena con los valores de las variables en el lugar de los corchetes

# Interpolacion de cadenas 
print(f'Mi nombre es {nombre} y tengo {edad} años') # devuelve la cadena con los valores de las variables en el lugar de los corchetes

#Transformacion de cadenas a listas y viceversa
cadena = 'Hola Mundo'
lista = list(cadena) # convierte la cadena en una lista de caracteres
print(lista)   
lista2 = ['H', 'o', 'l', 'a', ' ', 'M', 'u', 'n', 'd', 'o']
cadena2 = ''.join(lista2) # convierte la lista de caracteres en una cadena. join() une los elementos de la lista en una cadena, utilizando el string que lo llama como separador entre los elementos de la lista.
print(cadena2)

# Transformacion a numero
numero = '123456789'
numero_entero = int(numero)
numeor_flotante = float(numero)
print(numero_entero)
print(numeor_flotante)

# Comprobaciones varias
print(cadena1.isalpha()) # devuelve True si todos los caracteres de la cadena son letras
print(cadena1.isdigit()) # devuelve True si todos los caracteres de la cadena son numeros       



'''
 * DIFICULTAD EXTRA (opcional):
 * Crea un programa que analice dos palabras diferentes y realice comprobaciones
 * para descubrir si son:
 * - Palíndromos
 * - Anagramas
 * - Isogramas
 */'''

def es_palindromo(palabra):
    palabra = palabra.replace(' ', '').lower()
    palindroma = palabra [::-1]
    if palabra == palindroma:
        print(True)
    else:
        print(False)

es_palindromo('anita lava la tina')

def es_anagrama(palabra1, palabra2):
    if sorted(palabra1) == sorted(palabra2):
        print(True)
    else: print(False)

es_anagrama('coche', 'checo')
 


def es_heterograma(palabra):
    if len(palabra) == len(set(palabra)):
        print(True)
    else:
        print(False)

es_heterograma('murcielago')

def es_isograma_segundo_orden(palabra):
    if len(palabra) == (len(set(palabra)) * 2):
        print(True)
    
    else:
        print(False)


es_isograma_segundo_orden('coco')
