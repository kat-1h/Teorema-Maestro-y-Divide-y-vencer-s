def karatsuba(x, y):

    x = int(x)
    y = int(y)

    # caso base
    if x < 10 or y < 10:
        return x * y

    n = max(len(str(x)), len(str(y)))
    m = n // 2

    # dividir números
    a = x // 10**m
    b = x % 10**m
    c = y // 10**m
    d = y % 10**m

    # tres multiplicaciones recursivas
    z1 = karatsuba(a, c)
    z2 = karatsuba(b, d)
    z3 = karatsuba(a + b, c + d)

    return z1 * 10**(2*m) + (z3 - z1 - z2) * 10**m + z2


print(karatsuba("1234", "5678"))