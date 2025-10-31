import sympy as sp
import numpy as np

I = []
variables_x = []
valores_x = []
sustituciones_de_x = {}
funcion_input = input("Introduce la funcion: ")
funcion = sp.sympify(funcion_input)
a_valor = float(input("Introduce el valor de a: "))
b_valor = float(input("Introduce el valor de b: "))
k = int(input("Introduce el valor de k: "))
x, a, b = sp.symbols('x a b')
funcion_eval_a = funcion.subs(x, a_valor)
funcion_eval_b = funcion.subs(x, b_valor)
trapecio_simple = (b - a) * ((funcion_eval_a + funcion_eval_b) / 2)
I.append(trapecio_simple.subs({a: a_valor, b: b_valor}))
cont = 1
n = 1
while cont < k:
    x = sp.symbols('x')
    n *= 2
    h = (b_valor - a_valor) / n
    ec = 0
    for i in range(n + 1):
        x_i = sp.symbols('x_{}'.format(i))
        variables_x.append(x_i)
        if i == 0:
            valores_x.append(a_valor)
            ec += variables_x[i]
        elif n > i > 0:
            valores_x.append(valores_x[i - 1] + h)
            ec += 2 * (variables_x[i])
        elif i == n:
            valores_x.append(b_valor)
            ec += variables_x[i]
        sustituciones_de_x[x_i] = funcion.subs(x, valores_x[i])
    resultado2 = (h / 2) * (ec.subs(sustituciones_de_x))
    I.append(resultado2)
    variables_x = []
    valores_x = []
    cont += 1
matriz = np.zeros((k, k))
for i in range(matriz.shape[0]):
    matriz[i, 0] = I[i]
fila = matriz.shape[0]
columna = 1
while fila >= 1:
    for i in range(fila - 1):
        matriz[i, columna] = (((4 ** ((columna + 1) - 1) * matriz[i + 1, columna - 1]) - matriz[i, columna - 1])
                              / (4 ** ((columna + 1) - 1) - 1))
    columna += 1
    fila -= 1
print(matriz)
