def f(x):
    return x**2 - 4

a = 1
b = 3
eps = 1e-3
iterasi = 0

while (b - a) / 2 > eps:
    c = (a + b) / 2
    if f(c) == 0:
        break
    elif f(a) * f(c) < 0:
        b = c
    else:
        a = c
    iterasi += 1

akar = (a + b) / 2
print("Akar:", akar)
print("Jumlah iterasi:", iterasi)
