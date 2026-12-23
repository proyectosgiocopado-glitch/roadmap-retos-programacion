'''
RECURSIVIDAD

Una funcion recursiva es aquella que se lla a si misma, es decir, que se invoca a si misma dentro de su propio cuerpo.

'''



def funcion_recursiva(n):
    
    if n >= 0:
        print(n)
        funcion_recursiva(n-1) 
    



'''
* DIFICULTAD EXTRA (opcional):
 * Utiliza el concepto de recursividad para:
 * - Calcular el factorial de un número concreto (la función recibe ese número).
 * - Calcular el valor de un elemento concreto (según su posición) en la 
 *   sucesión de Fibonacci (la función recibe la posición).
 */
'''
def factorial(numero: int) -> int: 
    if numero < 0:
        print('no se puede sacar un factorial de un numero negativo')
        return 0
    elif numero == 0:
        return 1
    
    else: 
        return numero * factorial(numero - 1)


print(factorial(4))


def factorial1(numero):
    if numero > 0:
        print( numero * factorial(numero - 1))



# Sucesion Fibonacci,
#Posicion 0 1 2 3 4 5 6 7   8
#Valor````0 1 1 2 3 5 8 13 21


def fibonacci_iter(n: int) -> int:
    if n < 0:
        raise ValueError("La posición no puede ser negativa")

    a, b = 0, 1
    for paso in range(n):
        print(f"paso {paso}: a={a}, b={b}")
        a, b = b, a + b
    return a


print("Resultado fib(5):", fibonacci_iter(8))



