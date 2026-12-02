
'''
Estructuras de Datos
'''


# Lista[]
lista  = ['gio', 'jen', 'lobo'] # Mutables 

lista.append('jefe') # insersion
print(lista)

lista.remove('lobo')# eliminacion
print (lista)


lista[0] = 'adi' # actualizacion por posicion
print (lista)

lista.sort()# ordenacion
print(lista)

print(lista[1])# Acceso 

# Tupla()
tupla = ('gio', 'jen', 'lobo', 'adiel') # Inmutables

print(tupla[1])# Acceso

tupla = tuple(sorted(tupla)) #Ordenacion. Como las tuplas son inmutables lo que hace sorted es convertirla en una lista y ordenarlo
print(tupla)

# Set{}
my_set = {'gio', 'jen', 'lobo', 'adiel'} #Mutables Desordenados pero Unicos

my_set.add('señora') #insersion
print(my_set)

my_set.remove('gio') # eliminacion

print(my_set)





# Diccionario {:}

diccionario = {
    'yo' : 'gio',
    'nov' : 'jen',
    'her' : 'lob'
}

diccionario['abu'] = 'teresa' #Insersion
print(diccionario)

diccionario['yo'] = 'adi' #Actualizacion

del diccionario['nov'] # Eliminacion
print(diccionario)

diccionario = dict(sorted(diccionario.items())) # Ordenacion se hace el mismo truco que con las tuplas, se convierte en lista se ordena y luego se convierte en dict de nuevo
print( diccionario) 


print(diccionario['yo']) # Acceso



'''
* DIFICULTAD EXTRA (opcional):
 * Crea una agenda de contactos por terminal.
 * - Debes implementar funcionalidades de búsqueda, inserción, actualización y eliminación de contactos.
 
 * - Cada contacto debe tener un nombre y un número de teléfono.
 
 * - El programa solicita en primer lugar cuál es la operación que se quiere realizar, y a continuación
 *   los datos necesarios para llevarla a cabo.
 
 * - El programa no puede dejar introducir números de teléfono no numéricos y con más de 11 dígitos.
 *   (o el número de dígitos que quieras)
 
 * - También se debe proponer una operación de finalización del programa.
 */
'''




contactos = {
    'gio' : '472',
    'tutu' : '473',
    'señora' : '588'
}





def busqueda_contacto():
    
    busqueda = input(f'Cual es el contacto que deseas encontrar? ') 
    print(f'Nombre: {busqueda} Numero: {contactos[busqueda]}')

def agregar_contacto():
    nombre = input('Nombre de contacto: ')
    while True:
        entrada = input("Numero Telefonico: ")
        print(len(entrada))
        if len(entrada) == 11:
            
            try: 
                numero = int(entrada)    
                break  # Sale del bucle solo si la conversión tuvo éxito
            
            except ValueError:
                print("Entrada no válida. Debes escribir un número entero (sin letras ni decimales).")   
        else: 
            print('el numero telefonico debe contener 11 Numeros Vuelve a intentarlo')



    contactos[nombre] = numero
   
    print(f'Nuevo Contacto creado con exito ahora {nombre.capitalize()} con el numero telefonico: {numero} es tu nuevo contacto')
    print('Lista de contactos actualizada')
    mostrar_contactos()




def actualizar_contacto():
    nombre_actualizar = input('Contacto a actulizar: ')

    for key,value in contactos.items():
    
        if nombre_actualizar == key:
            nuevo_nombre = input('Actualizar nombre: ') 
            contactos[nuevo_nombre] = contactos.pop(key)
            nuevo_numero = input('Actualizar numero: ')
            contactos[nuevo_nombre] = nuevo_numero
            print('datos actualizados con exito Nombre: {nuevo_nombre} Numero: {nuevo_numero}')
            
            break

    print('Lista de contactos actualizada')
    mostrar_contactos()




def eliminar_contacto():
    contacto_a_eliminar = input('contacto a Eliminar: ')
    
    for key,value in contactos.items():

        if contacto_a_eliminar == key:
            contactos.pop(key)
            print(f'El contacto {contacto_a_eliminar} a sido Borrado')

            break
        else:
            print(f"El contacto '{contacto_a_eliminar}' no existe")
    
    print('Lista de contactos actualizada')


def mostrar_contactos():
    contador = 0
    print('Lista de Contactos')
    for key,value in contactos.items():
        contador += 1
        
        print(f'{contador}. {key} -> {value}')



def usuario():

    
    while True:
        mostrar_contactos()
        print('''    
    Buenas, que opercion desea realizar
        Buscar contacto -----> 1
        Agregar contacto ----> 2
        Actualizar contacto -> 3
        Eliminar contacto ---> 4
        Salir ---------------> 5
                ''')


        seleccionar = input('Seleccione una opcion: ')
        seleccionar = int(seleccionar)
        if seleccionar == 1: busqueda_contacto()

        elif seleccionar == 2: agregar_contacto()

        elif seleccionar == 3: actualizar_contacto()

        elif seleccionar == 4: eliminar_contacto()

        else:
            print('Bye') 
            break

    
usuario()