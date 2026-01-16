def f(x):
    return x**2 - 4

x_awal = 0
x_akhir = 5
dx = 0.1

x = x_awal
while x < x_akhir:
    if f(x) * f(x + dx) < 0:
        print(f"Interval akar ditemukan di [{x:.2f}, {x+dx:.2f}]")
        break
    x += dx
