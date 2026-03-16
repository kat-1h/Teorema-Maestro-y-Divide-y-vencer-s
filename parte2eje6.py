def sumar(A, B):
    n = len(A)
    C = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            C[i][j] = A[i][j] + B[i][j]
    return C


def restar(A, B):
    n = len(A)
    C = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            C[i][j] = A[i][j] - B[i][j]
    return C


def strassen(A, B):

    n = len(A)

    if n == 1:
        return [[A[0][0] * B[0][0]]]

    mitad = n // 2

    A11 = [fila[:mitad] for fila in A[:mitad]]
    A12 = [fila[mitad:] for fila in A[:mitad]]
    A21 = [fila[:mitad] for fila in A[mitad:]]
    A22 = [fila[mitad:] for fila in A[mitad:]]

    B11 = [fila[:mitad] for fila in B[:mitad]]
    B12 = [fila[mitad:] for fila in B[:mitad]]
    B21 = [fila[:mitad] for fila in B[mitad:]]
    B22 = [fila[mitad:] for fila in B[mitad:]]

    M1 = strassen(sumar(A11,A22), sumar(B11,B22))
    M2 = strassen(sumar(A21,A22), B11)
    M3 = strassen(A11, restar(B12,B22))
    M4 = strassen(A22, restar(B21,B11))
    M5 = strassen(sumar(A11,A12), B22)
    M6 = strassen(restar(A21,A11), sumar(B11,B12))
    M7 = strassen(restar(A12,A22), sumar(B21,B22))

    C11 = sumar(restar(sumar(M1,M4),M5),M7)
    C12 = sumar(M3,M5)
    C21 = sumar(M2,M4)
    C22 = sumar(restar(sumar(M1,M3),M2),M6)

    C = []
    for i in range(mitad):
        C.append(C11[i] + C12[i])
    for i in range(mitad):
        C.append(C21[i] + C22[i])

    return C

A = [[1,2],
     [3,4]]

B = [[5,6],
     [7,8]]

print(strassen(A,B))