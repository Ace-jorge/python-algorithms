from sympy import symbols

x = symbols('x')
valores_xi_minus1 = []
valores_xi = []
valores_fxi_minus1 = []
valores_fxi = []
valores_xi_plus1 = []


def ingresar_funcion():
    print("Ejemplo de como poner una ecuacion: -23.33+79.35*x-88.09*x**2+41.6*x**3-8.68*x**4+0.658*x**5")
    funcion_input = input("Introduce la ecuacion: ")
    funcion = eval(funcion_input)
    return funcion


funcion_buena = ingresar_funcion()


def secante_modificada(funcion):
    i = 0
    iteraciones = float(input("Ingrese el numero de iteraciones: "))
    valores_xi_minus1.append(float(input("Ingrese xi-1: ")))
    valores_xi.append(float(input("Ingrese xi: ")))
    print("I\t|\txi-1\t\t|\txi\t|\tf(xi-1)\t|\tf(xi)\t|\txi+1\t")
    while True:
        valores_fxi_minus1.append(funcion.subs(x, valores_xi_minus1[i]))
        valores_fxi.append(funcion.subs(x, valores_xi[i]))
        valores_xi_plus1.append(valores_xi[i] - ((valores_fxi[i] * (valores_xi_minus1[i] - valores_xi[i])) /
                                                 (valores_fxi_minus1[i] - valores_fxi[i])))
        valores_xi_minus1.append(valores_xi[i])
        valores_xi.append(valores_xi_plus1[i])
        print("{}\t|\t{}\t\t|\t{}\t|\t{}\t|\t{}\t|\t{}\t".format(i + 1, round(valores_xi_minus1[i], 4),
                                                                 round(valores_xi[i], 4),
                                                                 round(valores_fxi_minus1[i], 4),
                                                                 round(valores_fxi[i], 4),
                                                                 round(valores_xi_plus1[i], 4)))
        i += 1
        if i == iteraciones:
            break


secante_modificada(funcion_buena)
