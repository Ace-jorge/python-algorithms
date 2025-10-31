from sympy import symbols, sympify

funcion_evaluada_x = [0.0, 0.0, 0.0]
valores_de_x = [0.0, 0.0, 0.0]
x = symbols('x')


def ingresar_funcion():
    print("Ejemplo de como poner una ecuacion: -23.33+79.35*x-88.09*x**2+41.6*x**3-8.68*x**4+0.658*x**5")
    funcion_input = input("Introduce la ecuacion: ")
    funcion = sympify(funcion_input)
    return funcion


funcion_buena = ingresar_funcion()


def funcion_biseccion(funcion):
    error = float(input("Introduce el error en decimal: "))
    valores_de_x[0] = float(input("Ingrese un numero: "))
    valores_de_x[1] = float(input("Ingrese otro numero: "))
    print("\tx\t|\t\tfx")
    for i in range(3):
        if i < 2:
            funcion_evaluada_x[i] = funcion.subs(x, valores_de_x[i])
            print("{}\t\t|\t{}".format(round(valores_de_x[i], 4), round(funcion_evaluada_x[i], 4)))
        elif i == 2:
            valores_de_x[i] = (valores_de_x[0] + valores_de_x[1]) / 2
            funcion_evaluada_x[i] = funcion.subs(x, valores_de_x[i])
            print("{}\t|\t{}".format(round(valores_de_x[i], 4), round(funcion_evaluada_x[i], 4)))
    while True:
        ultima_posicion_valores_x_antes = len(valores_de_x) - 1
        ultima_posicion_valores_x_despues = len(valores_de_x)
        if funcion_evaluada_x[ultima_posicion_valores_x_antes] < 0:
            posicion_ultimo_positivo = None
            contador = len(funcion_evaluada_x) - 1
            for elemento in reversed(funcion_evaluada_x):
                if elemento > 0:
                    posicion_ultimo_positivo = contador
                    break
                contador -= 1
            valores_de_x.append((valores_de_x[ultima_posicion_valores_x_antes] +
                                 valores_de_x[posicion_ultimo_positivo]) / 2)
            funcion_evaluada_x.append(funcion.subs(x, valores_de_x[ultima_posicion_valores_x_despues]))
            print("{}\t|\t{}".format(round(valores_de_x[ultima_posicion_valores_x_despues], 4),
                                     round(funcion_evaluada_x[ultima_posicion_valores_x_despues], 4)))
        elif funcion_evaluada_x[ultima_posicion_valores_x_antes] > 0:
            posicion_ultimo_negativo = None
            contador = len(funcion_evaluada_x) - 1
            for elemento in reversed(funcion_evaluada_x):
                if elemento < 0:
                    posicion_ultimo_negativo = contador
                    break
                contador -= 1
            valores_de_x.append((valores_de_x[ultima_posicion_valores_x_antes] +
                                 valores_de_x[posicion_ultimo_negativo]) / 2)
            funcion_evaluada_x.append(funcion.subs(x, valores_de_x[ultima_posicion_valores_x_despues]))
            print("{}\t|\t{}".format(round(valores_de_x[ultima_posicion_valores_x_despues], 4),
                                     round(funcion_evaluada_x[ultima_posicion_valores_x_despues], 4)))
        if abs((valores_de_x[ultima_posicion_valores_x_despues] - valores_de_x[ultima_posicion_valores_x_antes]) /
               valores_de_x[ultima_posicion_valores_x_despues]) * 100 <= error:
            print("El valor de x es: ", round(valores_de_x[ultima_posicion_valores_x_despues], 4))
            break


funcion_biseccion(funcion_buena)
