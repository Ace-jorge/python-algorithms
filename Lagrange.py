import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

puntos_resaltar = []
puntos_x = []
puntos_y = []
L = []
L_resueltos = []
sustituciones_de_x = {}
variables_x = []
x = sp.symbols('x')


def Introducir_numeros():
    puntos_t = int(input("Introduce cuantos puntos quieres ingresar: "))
    for i in range(puntos_t):
        puntos_x.append(float(input("Ingrese el punto {} en x: ".format(i + 1))))
        puntos_y.append(float(input("Ingrese el punto {} en y: ".format(i + 1))))
        x_i = sp.symbols('x_{}'.format(i))
        variables_x.append(x_i)
        sustituciones_de_x[x_i] = puntos_x[i]
        puntos_resaltar.append("({} , {})".format(puntos_x[i], puntos_y[i]))
    return puntos_t


def Lagrange():
    puntos_t = Introducir_numeros()
    l_n = 1
    polinomio = 0
    for i in range(puntos_t):
        for j in range(puntos_t):
            if i != j:
                l_n *= (x - variables_x[j]) / (variables_x[i] - variables_x[j])
        L.append(l_n)
        L_resueltos.append(sp.simplify(L[i].subs(sustituciones_de_x)))
        polinomio += ((L_resueltos[i]) * (puntos_y[i]))
        print("L_{}: {}".format(i, L[i]))
        print("L_{}: {}".format(i, L_resueltos[i]))
        l_n = 1
    polinomio = sp.simplify(polinomio)
    print("P({}) = {}".format(puntos_t - 1, polinomio))
    # Grafica
    x_vals = np.linspace(min(puntos_x), max(puntos_x), 100)
    y_vals = [polinomio.subs(x, val) for val in x_vals]
    plt.figure(figsize=(8, 6))
    plt.plot(x_vals, y_vals, label='Polinomio interpolador de Lagrange', color='blue')
    plt.scatter(puntos_x, puntos_y, color='red', label='Puntos dados')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('Polinomio interpolador de Lagrange y puntos dados')
    plt.legend()
    plt.grid(True)
    plt.show()


Lagrange()
