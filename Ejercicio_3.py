import numpy as np

def f(x):
    return 2*np.sqrt(1-(x**2))

def rectangulo(n):
    a=-1
    b=1
    dx = (b - a) / n
 
    x = [a + i * dx for i in range(n + 1)]
    area = 0

    for i in range(n):
        area += (f(x[i]) *dx)
 
    return area

def trapecio(n):
    a=-1
    b=1
    dx = (b - a) / n
 
    x = [a + i * dx for i in range(n+1)]
    area = 0

    for i in range(n):
        area += ((f(x[i]) + f(x[i + 1]))/ 2)  * dx
 
    return area

def punto_medio(n):
    a=-1
    b=1
    dx = (b - a) / n
 
    x = [a + i * dx for i in range(n + 1)]
    area = 0

    for i in range(n):
        valor = (x[i] + x[i + 1])/2
        area += f(valor) * dx
 
    return area

i=10
while i <= 100:
    rectangulo_area = rectangulo(i)
    residuo_rectangulo = np.pi - rectangulo_area
    trapecio_area = trapecio(i)
    residuo_trapecio = np.pi - trapecio_area
    punto_medio_area = punto_medio(i)
    residuo_punto_medio = np.pi - punto_medio_area

    print("rectangulo: " , i)
    print(rectangulo_area)
    print(f"{residuo_rectangulo:.20f}")
    print("trapecio " , i)
    print(trapecio_area)
    print(f"{residuo_trapecio:.20f}")
    #print("punto medio " , i)
    #print(punto_medio_area)
    #print(f"{residuo_punto_medio:.20f}")

    #print(f"{i} & {trapecio_area:.8f}   ")
    #print(f"{i} & {punto_medio_area:.8f}   ")
    i += 10