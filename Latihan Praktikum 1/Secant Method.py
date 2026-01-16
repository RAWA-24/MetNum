def f(x):
    return x**2 - 4

x0 = 1
x1 = 3
eps = 1e-3
iterasi = 0

while abs(f(x1)) > eps:
    x2 = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
    x0, x1 = x1, x2
    iterasi += 1

print("Akar:", x1)
print("Jumlah iterasi:", iterasi)