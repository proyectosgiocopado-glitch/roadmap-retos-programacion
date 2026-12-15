
"""
VALOR Y REFERENCIA
"""


# Tipos de dato por valor
'''en el caso de los tipos de dato por valor, cuando se hace una asignación,
se está haciendo una copia del valor, por lo que si se modifica el valor de uno de ellos, el otro no se verá afectado.
la asignacion por valor se da en tipos de datos Primitivos e inmutables, como enteros, flotantes, booleanos cadenas de texto y tuplas.
'''
my_int_a = 10
my_int_b = my_int_a         
my_int_a = 30

print(my_int_a) 
print(my_int_b)  

# Tipos de dato por referencia
'''en el caso de los tipos de dato por referencia, cuando se hace una asignación,
se está haciendo una referencia a la misma dirección de memoria, 
por lo que si se modifica el valor de uno de ellos, el otro también se verá afectado.
la asignacion por referencia se da en tipos de datos mutables, como listas, diccionarios y conjuntos.
'''
my_list_a = [10,20, 30, 40, 50, 60, 70, 80, 90, 100]
my_list_b = my_list_a
my_list_a[0] = 1000

print(my_list_a)
print(my_list_b)



'''
* DIFICULTAD EXTRA (opcional):
 * Crea dos programas que reciban dos parámetros (cada uno) definidos como variables anteriormente.
 * - Cada programa recibe, en un caso, dos parámetros por valor, y en otro caso, por referencia.
 *   Estos parámetros los intercambia entre ellos en su interior, los retorna, y su retorno
 *   se asigna a dos variables diferentes a las originales. A continuación, imprime el valor de las
 *   variables originales y las nuevas, comprobando que se ha invertido su valor en las segundas.
 *   Comprueba también que se ha conservado el valor original en las primeras.
 */'''


# Por Valor
 
def asignacion_por_valor(a,b)-> tuple:
    temp = a
    a = b
    b = temp
    return a,b

d = 10
e = 20


valor_a, valor_b = asignacion_por_valor(d,e)
print(f'valor original de d: {d} y e: {e}')
print(f'valor intercambiado de d: {valor_a} y e: {valor_b}')

# Por Referencia
def asignacion_por_referencia(a,b):
    temp = a[0]
    a[0] = b[0]
    b[0] = temp
    return a,b  

c=[10,11,12]
d=[20,21,22]

valor_a, valor_b = asignacion_por_referencia(c,d)
print(f'valor original de c: {c} y d: {d}')
print(f'valor intercambiado de c: {valor_a} y d: {valor_b}')