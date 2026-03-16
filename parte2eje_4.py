def potencia(a, b):

    # caso base
    if b == 0:
        return 1

    mitad = potencia(a, b // 2)

    # si b es par
    if b % 2 == 0:
        return mitad * mitad
    
    # si b es impar
    else:
        return a * mitad * mitad


print(potencia(2, 10))