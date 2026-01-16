def f(x):
    return x**2 - 4

a = 1
b = 3
eps = 1e-3
iterasi = 0

while True:
    c = b - f(b) * (b - a) / (f(b) - f(a))
    if abs(f(c)) < eps:
        break
    if f(a) * f(c) < 0:
        b = c
    else:
        a = c
    iterasi += 1

print("Akar hampiran:", c)
print("Jumlah iterasi:", iterasi)