import sympy as sp
import numpy as np
valores_de_y = []
valores_x_sustituir = {}
valores_de_x = 0
icognitas_x = []
a = []

total_de_x = 0
x, y = sp.symbols('x y')

n = int(input("Introduce el numero de filas: "))
def Introducir_datos():
    total_de_x = int(input("Introduce el numero total de x"))
    num_x = 1
    valores_de_x = np.empty((n,total_de_x))
    for i in range(n):
        print("Fila {}:".format(i+1))
        valores_de_y.append(float(input("Introduce el valor en y: ")))
        for j in range(total_de_x):
            if i == 0:
                x_num_x = sp.symbols('x_{}'.format(num_x))
                a_j = sp.symbols('a_{}'.format(j))
                icognitas_x.append(x_num_x)
                a.append(a_j)
                num_x += 1
                valores_de_x[i, j] = float(input("Ingrese el valor de {}: ".format(x_num_x)))
                if i == 0 and num_x > total_de_x:
                    a_j1 = sp.symbols('a_{}'.format(j + 1))
                    a.append(a_j1)
            elif i >= 1:
                valores_de_x[i, j] = float(input("Ingrese el valor de x_{}: ".format(j + 1)))
    return valores_de_x

def Regresion_lineal():
    matriz_val_x = Introducir_datos()
    sumatorias_x = {}
    sumatorias_x_2 = {}
    sumatorias_x_x = {}
    sumatorias_x_y = {}
    sumatorias_x_v = 0
    sumatorias_x_2_v = 0
    sumatorias_x_x_v = 0
    sumatorias_x_y_v = 0
    sumatorias_x_y_list = []
    sistema_ecuaciones = [0,0,0,0,0,0]
    sumatoria_y = sum(valores_de_y)
    for columna in range(len(matriz_val_x[0])):
        for fila in range(len(matriz_val_x)):
            sumatorias_x_v += np.sum(matriz_val_x[fila, columna])
            sumatorias_x_2_v += np.sum(matriz_val_x[fila, columna] ** 2)
            sumatorias_x_y_v += np.sum(matriz_val_x[fila, columna] * valores_de_y[fila])
            if columna < len(matriz_val_x[0]) - 1:
                sumatorias_x_x_v += np.sum(matriz_val_x[fila, columna] * matriz_val_x[fila, columna + 1])
            elif columna == len(matriz_val_x[0]) - 1:
                sumatorias_x_x_v += np.sum(matriz_val_x[fila, columna] * matriz_val_x[fila, columna - 1])


        sumatorias_x[icognitas_x[columna]] = sumatorias_x_v
        sumatorias_x_2[icognitas_x[columna]**2] = sumatorias_x_2_v
        sumatorias_x_y[icognitas_x[columna]*y] = sumatorias_x_y_v
        sumatorias_x_y_list.append(sumatorias_x_y_v)
        if columna < len(matriz_val_x[0]) - 1:
            sumatorias_x_x[icognitas_x[columna] * icognitas_x[columna+1]] = sumatorias_x_x_v
            sumatorias_x_v = 0
            sumatorias_x_2_v = 0
            sumatorias_x_x_v = 0
            sumatorias_x_y_v = 0
        elif columna == len(matriz_val_x[0]) - 1:
            sumatorias_x_x[icognitas_x[columna] * icognitas_x[columna-1]] = sumatorias_x_x_v
            sumatorias_x_v = 0
            sumatorias_x_2_v = 0
            sumatorias_x_x_v = 0
            sumatorias_x_y_v = 0
    print("Σx_n = {}".format(sumatorias_x))
    print("Σy = {}".format(sumatoria_y))
    print("Σx_n**2 = {}".format(sumatorias_x_2))
    print("Σx_nx_n = {}".format(sumatorias_x_x))
    print("Σx_ny = {}".format(sumatorias_x_y))
    diccionario_sumatoria_y = {'y': sumatoria_y}
    diccionario_sustituciones = {**sumatorias_x, **sumatorias_x_2, **sumatorias_x_x, **sumatorias_x_y,
                                 **diccionario_sumatoria_y}
    formula_y = (n * a[0])
    for i in range(len(icognitas_x) + 1):
        formula_x_y = (icognitas_x[i - 1] * a[0])
        for j in range(len(icognitas_x)):
            if i == 0:
                formula_y += + (icognitas_x[j] * a[j + 1])
                sistema_ecuaciones[i] = sp.Eq(formula_y, sumatoria_y)
            else:
                formula_x_y += ((icognitas_x[i - 1] * (icognitas_x[j])) * a[j + 1])
                sistema_ecuaciones[i] = sp.Eq(formula_x_y, sumatorias_x_y_list[i - 1])
    sistemas_ecuaciones_st = []
    print("Sistema de ecuaciones sin sustituir valores:")
    for i in range(len(sistema_ecuaciones)):
        print("{}".format(sistema_ecuaciones[i]))
        sistemas_ecuaciones_st.append(sistema_ecuaciones[i].subs(diccionario_sustituciones))
    print("Sistema de ecuaciones sustituidas")
    for i in range(len(sistemas_ecuaciones_st)):
        print("{}".format(sistemas_ecuaciones_st[i]))

    ecuaciones_ordenadas = []
    ecuaciones_ordenadas_desp = []
    duplicado = False

    for i in range(len(sistemas_ecuaciones_st)):
        ecuaciones_ordenadas_reciclaje = sorted(sistemas_ecuaciones_st, key=lambda ecuacion:
        abs(ecuacion.args[0].as_coefficients_dict()[a[i]]), reverse=True)
        ecuaciones_ordenadas.append(ecuaciones_ordenadas_reciclaje[0])
        ecuaciones_ordenadas_desp.append(sp.solve(ecuaciones_ordenadas[i],a[i])[0])
    for elemento in ecuaciones_ordenadas:
        if ecuaciones_ordenadas.count(elemento) > 1:
            duplicado = True

    if duplicado is False:
        cont = 1
        print("Ecuaciones despejadas")
        for i in range(len(ecuaciones_ordenadas_desp)):
            print("{}".format(ecuaciones_ordenadas_desp[i]))
        valor_inicial_a = 0
        valores_de_a = {}
        i = 0
        error = float(input("Introduce el error para resolver el sistema de ecuaciones: "))
        for i in range(len(a)):
            valores_de_a[a[i]] = 0
        valores_de_a_list = list(valores_de_a.values())
        romper_bucle = False
        valores_de_a_copia = valor_inicial_a.copy()
        while True:
            cont = 1
            for i in range(len(ecuaciones_ordenadas_desp)):
                valores_de_a_copia[a[i]] = ecuaciones_ordenadas_desp[i].subs(valores_de_a)
            valores_de_a_list_copia = list(valores_de_a_copia.values())
            for i in range(len(ecuaciones_ordenadas_desp)):
                if abs(1 - (valores_de_a_list[i] / valores_de_a_list_copia[i])) <= error:
                    cont += 1
                    if cont >= len(ecuaciones_ordenadas_desp):
                        romper_bucle = True
            if romper_bucle:
                break
            valores_de_a = valores_de_a_copia.copy()
            valores_de_a_list = list(valores_de_a.values())
            for i in range(len(valores_de_a)):
                print("{}\t".format(valores_de_a[i]), end="")
            print()
    else:
        print("Ecuaciones despejadas")
        ecuaciones_sin_ordenadar = []
        for i in range(len(sistemas_ecuaciones_st)):
            ecuaciones_sin_ordenadar.append(sp.solve(sistemas_ecuaciones_st[i], a[i])[0])
            print("{}".format(ecuaciones_sin_ordenadar[i]))
        valores_de_a = {}
        error = float(input("Introduce el error para resolver el sistema de ecuaciones: "))
        for i in range(len(a)):
            valores_de_a[a[i]] = 0
        valores_de_a_list = list(valores_de_a.values())
        valores_de_a_copia = valores_de_a.copy()
        romper_bucle = False
        while True:
            cont = 1
            for i in range(len(ecuaciones_sin_ordenadar)):
                valores_de_a_copia[a[i]] = ecuaciones_sin_ordenadar[i].subs(valores_de_a)
                valores_de_a = valores_de_a_copia.copy()
            valores_de_a_list_copia = list(valores_de_a_copia.values())
            for i in range(len(ecuaciones_sin_ordenadar)):
                xd = abs(1 - (valores_de_a_list[i] / valores_de_a_list_copia[i]))
                if xd <= error:
                    cont += 1
                    if cont >= len(ecuaciones_sin_ordenadar):
                        romper_bucle = True
            if romper_bucle:
                break
            valores_de_a_list = list(valores_de_a.values())
            for i in range(len(valores_de_a)):
                print("a_{}: {}\t".format(i,valores_de_a_list[i], end=""))
            print()

Regresion_lineal()
