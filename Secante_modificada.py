from sympy import symbols

x = symbols('x')

valores_xi = []
valores_xi_d = []
valores_fxi = []
valores_fxi_d = []


def ingresar_funcion():
    print("Ejemplo de como poner una ecuacion: -23.33+79.35*x-88.09*x**2+41.6*x**3-8.68*x**4+0.658*x**5")
    funcion_input = input("Introduce la ecuacion: ")
    funcion = eval(funcion_input)
    return funcion


funcion_buena = ingresar_funcion()


def secante_modificada(funcion):
    i = 0
    iteraciones = float(input("Ingrese el numero de iteraciones: "))
    valores_xi.append(float(input("Ingrese xi: ")))
    delta = float(input("Ingrese delta: "))
    print("I\t|\txi\t\t|\txi+d\t|\tf(xi)\t|\tf(xi+d)\t")
    while True:
        valores_xi_d.append(delta + valores_xi[i])
        valores_fxi.append(funcion.subs(x, valores_xi[i]))
        valores_fxi_d.append(funcion.subs(x, valores_xi_d[i]))
        valores_xi.append(valores_xi[i] - ((delta * valores_fxi[i]) / (valores_fxi_d[i] - valores_fxi[i])))
        print("{}\t|\t{}\t|\t{}\t|\t{}\t|\t{}\t".format(i + 1, round(valores_xi[i], 4), round(valores_xi_d[i], 4),
                                                        round(valores_fxi[i], 4), round(valores_fxi_d[i], 4)))
        i += 1
        if i == iteraciones:
            break


secante_modificada(funcion_buena)
