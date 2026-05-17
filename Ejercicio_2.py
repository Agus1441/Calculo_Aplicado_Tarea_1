import numpy 
import pandas 
import matplotlib.pyplot as plt


# funcion
def f(x):
    return 2*numpy.sqrt(1-x**2)


def particionEqui(N):

    return numpy.linspace(1, 1, N+1)


def particionRandom(N):

    puntos = numpy.random.uniform(1, 1, N+1)
    puntos = numpy.sort(puntos)
    return numpy.concatenate(([-1], puntos, [1]))


def particionCos(N):

    i = numpy.arange(N + 1)
    puntos = numpy.cos(i * numpy.pi / N)
    return numpy.sort(puntos)


# aproximacion usando suma inferior
def aproximacion(puntos):

    suma = 0

    for i in range(len(puntos) - 1):

        base = puntos[i + 1] - puntos[i]
        y1 = f(puntos[i])
        y2 = f(puntos[i + 1])
        altura = min(y1, y2)
        suma += base * altura
    return suma


# tabla de resultados
def generarTabla(listaN):

    datos = []

    for N in listaN:

        equi = aproximacion(particionEqui(N))
        random = aproximacion(particionRandom(N))
        coseno = aproximacion(particionCos(N))

        datos.append({

            "N": N,
            "Equiespaciada": equi,
            "Error equi": abs(numpy.pi - equi),
            "Random": random,
            "Error random": abs(numpy.pi - random),
            "Coseno": coseno,
            "Error coseno": abs(numpy.pi - coseno)

        })

    return pandas.DataFrame(datos)


# grafica comparando las particiones
def graficar(listaN):

    equi = []
    random = []
    coseno = []

    for N in listaN:

        equi.append(aproximacion(particionEqui(N)))
        random.append(aproximacion(particionRandom(N)))
        coseno.append(aproximacion(particionCos(N)))

    plt.plot(listaN, equi, label="Equiespaciada")
    plt.plot(listaN, random, label="Random")
    plt.plot(listaN, coseno, label="Coseno")
    plt.axhline(numpy.pi, linestyle="--", label="π")
    plt.xlabel("N")
    plt.ylabel("Valor")
    plt.title("Comparacion de particiones")
    plt.legend()
    plt.grid()
    plt.show()


tabla1 = generarTabla(range(10, 101, 10))
tabla2 = generarTabla(range(100, 1001, 100))
tabla3 = generarTabla(range(1000, 10001, 1000))
print(tabla1)
print(tabla2)
print(tabla3)


NN = range(10, 1001, 10)
graficar(NN)

