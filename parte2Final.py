"""2 diga que hace el siguiente algoritmo y cual es su coste en funcion de n"""

int misteri (int n) {
    int f = 1;
    for (int i = 2; i ≤ n; ++i)
        f *= i;
    return f;
}


    """
    Función: misteri(n)

    Descripción:
    Esta función calcula el factorial de un número entero n.
    El factorial de n (n!) es el producto de todos los números
    enteros positivos desde 1 hasta n.

    Matemáticamente:
        n! = 1 × 2 × 3 × ... × n

    Parámetros:
        n (int): número entero positivo

    Retorna:
        int: el factorial de n
    """

    # Inicializa la variable f en 1
    f = 1

    # Recorre los números desde 2 hasta n
    for i in range(2, n + 1):
        # Multiplica acumulativamente los valores
        f *= i

    # Retorna el resultado final
    return f


"""
ANÁLISIS DE COMPLEJIDAD

El algoritmo utiliza un ciclo que recorre los valores desde 2 hasta n.

Número de iteraciones del ciclo:
    n - 1

En cada iteración se realiza:"""
    - una multiplicación
    - una asignación

Cada operación tiene costo constante O(1).

Por lo tanto, el tiempo total del algoritmo es proporcional a n.

Complejidad temporal:
    T(n) = O(n)

Complejidad espacial:
    O(1), ya que solo utiliza una variable adicional (f).
"""


# Ejemplo de uso
resultado = misteri(5)
print("Factorial:, resultado)

""""