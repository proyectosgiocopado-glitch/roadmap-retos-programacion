
try:
    print(10/1)
    print('Holi')

except Exception as e:
    raise ZeroDivisionError


'''
* DIFICULTAD EXTRA (opcional):
 * Crea una función que sea capaz de procesar parámetros, pero que también
 * pueda lanzar 3 tipos diferentes de excepciones (una de ellas tiene que
 * corresponderse con un tipo de excepción creada por nosotros de manera
 * personalizada, y debe ser lanzada de manera manual) en caso de error.
 * - Captura todas las excepciones desde el lugar donde llamas a la función.
 * - Imprime el tipo de error.
 * - Imprime si no se ha producido ningún error.
 * - Imprime que la ejecución ha finalizado. 
 */
'''
class EstructuraVaciaError(Exception):
    pass



def division_lista(lista: list):
    if len(lista) == 0:
        raise EstructuraVaciaError (f'la Lista esta vacia')
    elif lista[1] == 0:
        raise ZeroDivisionError('no se puede divifdsfasdfad')
    elif type(lista[1]) == str or type(lista[0]) == str:
        raise TypeError()
    else:
        division = lista[0] / lista[1]
        print(division)
 


lista = [100,0]


try:
    division_lista(lista)
      
except ZeroDivisionError as e:
        print(f'No puedes dividir entre cero. {e}')
except TypeError as e:
    print(f'ambos Valores deben ser numericos. {e}')
else:
    print('No se ha producido ningun error')
finally:
    print('La ejecucion a finalizado')



