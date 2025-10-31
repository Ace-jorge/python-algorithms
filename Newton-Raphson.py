from sympy import symbols, diff, sympify

valores_xi = []
valores_Fxi = []
valores_Fxi_prima = []
valores_xi_1 = []

x = symbols('x')


def ingresar_funcion():
    print("Ejemplo de como poner una ecuacion: -0.9*x**2+1.7*x+2.5")
    funcion_input = input("Introduce la ecuacion: ")
    return funcion_input


funcion_buena = ingresar_funcion()


def Newton_Raphson(funcion):
    iteraciones = float(input("Ponga el numero de iteraciones: "))
    i = 0
    valores_xi.append(float(input("Ingresa xi: ")))
    funcion_evaluar = sympify(funcion)
    funcion_derivada = diff(funcion, x)
    print("I\t|\txi\t|\tf(xi)|\tf'(xi)|\txi+1\t")
    while True:
        valores_Fxi.append(funcion_evaluar.subs(x, valores_xi[i]))
        valores_Fxi_prima.append(funcion_derivada.subs(x, valores_xi[i]))
        valores_xi_1.append(valores_xi[i] - (valores_Fxi[i] / valores_Fxi_prima[i]))
        print("{}\t|{}\t|{}\t|{}\t|{}".format(i + 1, valores_xi[i], valores_Fxi[i], 4,
                                              valores_Fxi_prima[i], valores_xi_1[i], 4))
        i += 1
        valores_xi.append(valores_xi_1[i - 1])
        if i == iteraciones:
            break


Newton_Raphson(funcion_buena)
