def max_min(arr, izq, der):

    # Caso base: un solo elemento
    if izq == der:
        return arr[izq], arr[izq]

    # Caso base: dos elementos
    if der == izq + 1:
        if arr[izq] < arr[der]:
            return arr[izq], arr[der]
        else:
            return arr[der], arr[izq]

    # Dividir
    medio = (izq + der) // 2

    min1, max1 = max_min(arr, izq, medio)
    min2, max2 = max_min(arr, medio + 1, der)

    # Combinar
    minimo = min(min1, min2)
    maximo = max(max1, max2)

    return minimo, maximo


lista = [12, 5, 8, 20, 3, 15]

minimo, maximo = max_min(lista, 0, len(lista)-1)

print("Mínimo:", minimo)
print("Máximo:", maximo)