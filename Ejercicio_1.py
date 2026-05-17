import numpy 
import pandas 
import matplotlib.pyplot as plt
import math


def f(x):
    temp = 1 - x**2
    temp = numpy.maximum(temp, 0)
    return 2 * numpy.sqrt(temp)

def sumaSup(N):
    Xi =-1 #punto inicial y final 
    Xf= 1
    puntos = numpy.linspace(Xi, Xf, N+1)
    sum =0
    for i in range(N):
        xi = numpy.linspace(puntos[i], puntos[i+1], 100)
        sum += numpy.max(f(xi)) * (Xf-Xi)/ N
    return sum

def sumaInf(N):
    Xi =-1 #punto inicial y final
    Xf= 1
    puntos = numpy.linspace(Xi, Xf, N+1)
    sum =0
    for i in range(N):
        xi = numpy.linspace(puntos[i], puntos[i+1], 100)
        sum += numpy.min(f(xi)) * (Xf-Xi)/ N
    
    return sum

def generarTabla(NN):
    puntos = []
    for N in NN:
        inf = sumaInf(N)
        sup = sumaSup(N)
        
        puntos.append({
            "N": N,
            "Suma inferior": inf,
            "Suma superior": sup,
        })
    return pandas.DataFrame(puntos)




def graficar(NN):
    inferiores = []
    superiores = []
    for N in NN:
        inferiores.append(sumaInf(N))
        superiores.append(sumaSup(N))
    
    plt.figure()
    plt.plot(NN, inferiores, label="Suma inferior")
    plt.plot(NN, superiores, label="Suma superior")
    plt.axhline(y=numpy.pi, linestyle="--", label="π (valor real)")
    plt.xlabel("N")
    plt.ylabel("Aproximación")
    plt.title("Convergencia de sumas")
    plt.legend()
    plt.grid()
    plt.show()


NN = list(range(10, 1001, 10))
graficar(NN)
tabla1 = generarTabla(range(10, 101, 10))
tabla2 = generarTabla(range(100, 1001, 100))
tabla3 = generarTabla(range(1000, 10001, 1000))

print(tabla1)
print(tabla2)
print(tabla3)

