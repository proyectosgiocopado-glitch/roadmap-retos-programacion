
'''
Funciones definidas por el usuario
'''

# Funcion Simple

def saludar(nombre):
    print(f'hola {nombre} como estas?')
nombre = 'gio' 


#funcion con retorno
def saludar_grosero():
    return ('como estas fracasado?') #return a diferencia de print, da un valor que se puede almacenar en una variable

print(saludar_grosero())

#funcion con argumento
def saludar_argumento(nombre):
    print (f'hola {nombre} como estas?')

saludar_argumento('gios')


#funcion con argumento predefinido
def saludar_aldo(nombre= 'aldo'):
    print (f'hola {nombre} como estas?')


#funcion con varios argumentos
def varios_arg(saludo, nombre):
    print(saludo,nombre)

varios_arg('holi','gio')

#funcion varios argumentos Predeterminados
def varios_arg_default(saludo= 'Hola', nombre= 'jen'):
    print(saludo, nombre)

varios_arg_default('hi', 'regis') #al definir los valores de los argumentos se definen en el orden en que la funcion recibe los valores, 
#varios_arg_default(nombre = 'regis', saludo = 'regis') si se quiere definir en diferente orden solo se especifica a que argumento corresponde cada valor


#Funcion con varios retornos

def multiple_return():
    return 'gio', 'copado' # retorna varios valores en una tupla

print(multiple_return())

nombre, apellido = multiple_return() # los valores se pueden desempaquetar de esta manera 
print(nombre)
print(apellido)

#Funcion con un numero variable de argumentos
def varios_arg(*nombre):
    for i in nombre:
        print(f'hola {i} como estas')

varios_arg('gio','regis','jen','arturo')


#funcion con un numero variable de key y values
def varios_arg_key(**nombres):
    for parm, name in nombres.items():
        print(name , parm)

varios_arg_key(yo='gio',hermana='regis',novia='jen',hermano='arturo')




'''
Funcion dentro de funcion
'''

def funcion_grande():
    def funcion_pequeña():
        print('holi pozoli')
    funcion_pequeña()

funcion_grande()




'''
Funciones del lenguaje (built in)
'''


print('Adiel Giovanni Lopez Copado')

print(len('Adiel Giovanni Lopez Copado'))#funcion, son funciones que funcionan con cualquier tipo de datos 


print('Adiel Giovanni Lopez Copado'.upper())# Metodo, funciona con un tipo especifico de dato


'''
Variables Locales y Globales
'''

variable_global = 'Python'



def hola_python():
    variable_local = 'hola'
    print(f'{variable_local} {variable_global}')


print(variable_global)
#print(variable_local) no se puede acceder, porque la variable esta definida dentro de la funcion
hola_python()


'''
DIFICULTAD EXTRA (opcional):
 * Crea una función que reciba dos parámetros de tipo cadena de texto y retorne un número.
 * - La función imprime todos los números del 1 al 100. Teniendo en cuenta que:
 *   - Si el número es múltiplo de 3, muestra la cadena de texto del primer parámetro.
 *   - Si el número es múltiplo de 5, muestra la cadena de texto del segundo parámetro.
 *   - Si el número es múltiplo de 3 y de 5, muestra las dos cadenas de texto concatenadas.
 *   - La función retorna el número de veces que se ha impreso el número en lugar de los textos.
 *
 * Presta especial atención a la sintaxis que debes utilizar en cada uno de los casos.
 * Cada lenguaje sigue una convenciones que debes de respetar para que el código se entienda.
'''

def extra(text1= 'texto numero 1', text2= 'texto numero 2'):
    cantidad_numero = 0
    for i in range(1,101):
        
        if i % 3 == 0 and i % 5 == 0:
            print(text1,'y', text2) 

        elif i % 3 == 0:
            print(text1) 
        
        elif i % 5 == 0:
            print(text2)

        else:
            cantidad_numero += 1
            print(i)
    return cantidad_numero

extra()
numeros = extra()
print ('cantidad de veces que se imprimio un numero ', numeros)

