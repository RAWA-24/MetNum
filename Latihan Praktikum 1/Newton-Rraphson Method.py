def f(x):
    return x**2 - 4

def df(x):
    return 2*x

x = 3
eps = 1e-3
iterasi = 0

while abs(f(x)) > eps:
    x = x - f(x) / df(x)
    iterasi += 1

print("Akar hampiran:", x)
print("Jumlah iterasi:", iterasi)