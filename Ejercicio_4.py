import numpy as np
import random as random 

def f(x):
    return 2*np.sqrt(1-(x**2))

def integracion_montecarlo(N):
    puntos_curva = 0

    for i in range(N):
        random_1 = random.random()
        x = 1 - (random_1 * 2)

        random_2 = random.random()
        y = random_2 * 2


        if y < f(x):
            puntos_curva = puntos_curva + 1

    return 4*(puntos_curva/N)



