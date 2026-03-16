def buscar_matriz(M, x, fila_ini, fila_fin, col_ini, col_fin):

    if fila_ini > fila_fin or col_ini > col_fin:
        return False

    fila_mid = (fila_ini + fila_fin) // 2
    col_mid = (col_ini + col_fin) // 2

    centro = M[fila_mid][col_mid]

    if centro == x:
        return True

    if x < centro:
        return (
            buscar_matriz(M, x, fila_ini, fila_mid-1, col_ini, col_mid-1) or
            buscar_matriz(M, x, fila_ini, fila_mid-1, col_mid, col_fin) or
            buscar_matriz(M, x, fila_mid, fila_fin, col_ini, col_mid-1)
        )

    else:
        return (
            buscar_matriz(M, x, fila_mid+1, fila_fin, col_mid+1, col_fin) or
            buscar_matriz(M, x, fila_ini, fila_mid, col_mid+1, col_fin) or
            buscar_matriz(M, x, fila_mid+1, fila_fin, col_ini, col_mid)
        )
        
M = [
[1,4,7],
[2,5,8],
[3,6,9]
]

print(buscar_matriz(M,6,0,2,0,2))