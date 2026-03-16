"""Ejercicio 1: Suma de un arreglo
Implementa un algoritmo que calcule la suma de los elementos de un arreglo utilizando Divide y
Vencerás. Formula la recurrencia que describe su complejidad y resuélvela."""
lista = [5, 8, 3, 6, 2, 9]
def suma_arreglo(arreglo, izq, der):

    # Caso base
    if izq == der:
        return arreglo[izq]

    # Encontrar mitad
    medio = (izq + der) // 2

    # Dividir y resolver
    suma1 = suma_arreglo(arreglo, izq, medio)
    suma2 = suma_arreglo(arreglo, medio + 1, der)

    # Combinar resultados
    return suma1 + suma2




resultado = suma_arreglo(lista, 0, len(lista) - 1)

print("Suma total:", resultado, )