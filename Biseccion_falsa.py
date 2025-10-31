from sympy import symbols

valores_xl = [0.0]
valores_xu = [0.0]
funcion_Fxl = [0.0]
funcion_Fxu = [0.0]
valores_xr = [0.0]
funcion_Fxr = [0.0]
error = [0.0]
x = symbols('x')


def ingresar_funcion():
    print("Ejemplo de como poner una ecuacion: -12-21*x+18*x**2-2.75*x**3")
    funcion_input = input("Introduce la ecuacion: ")
    funcion = eval(funcion_input)
    return funcion


funcion_buena = ingresar_funcion()


def funcion_biseccion_falsa(funcion):
    error_input = float(input("Ingresa el error: "))
    valores_xl[0] = float(input("Ingresa xl: "))
    valores_xu[0] = float(input("Ingresa xu: "))
    funcion_Fxl[0] = funcion.subs(x, valores_xl[0])
    funcion_Fxu[0] = funcion.subs(x, valores_xu[0])
    valores_xr[0] = valores_xu[0] - (
            (funcion_Fxu[0] * (valores_xl[0] - valores_xu[0])) / (funcion_Fxl[0] - funcion_Fxu[0]))
    funcion_Fxr[0] = funcion.subs(x, valores_xr[0])
    print("xl\t\t|\txu\t\t|\tF(xl)\t|\tF(xu)\t|\txr\t\t|\tF(xr)\t|\terror")
    print("{}\t|\t{}\t\t|\t{}\t|\t{}\t\t|\t{}\t|\t{}\t|".format(round(valores_xl[0], 4),
                                                                round(valores_xu[0], 4), round(funcion_Fxl[0], 4),
                                                                round(funcion_Fxu[0], 4), round(valores_xr[0], 4),
                                                                round(funcion_Fxr[0], 4)))
    while True:
        ultima_posicion = len(valores_xr) - 1
        nueva_posicion = len(funcion_Fxl)
        if valores_xr[ultima_posicion] < 0:
            if funcion_Fxl[ultima_posicion] < 0:
                valores_xl.append(valores_xr[ultima_posicion])
                funcion_Fxl.append(funcion_Fxr[ultima_posicion])
                valores_xu.append(valores_xu[ultima_posicion])
                funcion_Fxu.append(funcion_Fxu[ultima_posicion])
                valores_xr.append(valores_xu[nueva_posicion] - (
                        (funcion_Fxu[nueva_posicion] *
                         (valores_xl[nueva_posicion] - valores_xu[nueva_posicion])) /
                        (funcion_Fxl[nueva_posicion] - funcion_Fxu[nueva_posicion])))
                funcion_Fxr.append(funcion.subs(x, valores_xr[nueva_posicion]))
                error.append(abs((valores_xr[nueva_posicion] - valores_xr[ultima_posicion]) /
                                 (valores_xr[nueva_posicion])) * 100)
                print("{}\t|\t{}\t|\t{}\t|\t{}\t|\t{}\t|\t{}\t|\t{}".format(round(valores_xl[nueva_posicion], 4),
                                                                            round(valores_xu[nueva_posicion], 4),
                                                                            round(funcion_Fxl[nueva_posicion], 4),
                                                                            round(funcion_Fxu[nueva_posicion], 4),
                                                                            round(valores_xr[nueva_posicion], 4),
                                                                            round(funcion_Fxr[nueva_posicion], 4),
                                                                            round(error[nueva_posicion], 4)))
            elif funcion_Fxu[ultima_posicion] < 0:
                valores_xu.append(valores_xr[ultima_posicion])
                funcion_Fxu.append(funcion_Fxr[ultima_posicion])
                valores_xl.append(valores_xl[ultima_posicion])
                funcion_Fxl.append(funcion_Fxl[ultima_posicion])
                valores_xr.append(valores_xu[nueva_posicion] - (
                        (funcion_Fxu[nueva_posicion] *
                         (valores_xl[nueva_posicion] - valores_xu[nueva_posicion])) /
                        (funcion_Fxl[nueva_posicion] - funcion_Fxu[nueva_posicion])))
                funcion_Fxr.append(funcion.subs(x, valores_xr[nueva_posicion]))
                error.append(abs((valores_xr[nueva_posicion] - valores_xr[ultima_posicion]) /
                                 (valores_xr[nueva_posicion])) * 100)
                print("{}\t|\t{}\t|\t{}\t|\t{}\t|\t{}\t|\t{}\t|\t{}".format(round(valores_xl[nueva_posicion], 4),
                                                                            round(valores_xu[nueva_posicion], 4),
                                                                            round(funcion_Fxl[nueva_posicion], 4),
                                                                            round(funcion_Fxu[nueva_posicion], 4),
                                                                            round(valores_xr[nueva_posicion], 4),
                                                                            round(funcion_Fxr[nueva_posicion], 4),
                                                                            round(error[nueva_posicion], 4)))
            elif valores_xr[ultima_posicion] > 0:
                if funcion_Fxl[ultima_posicion] > 0:
                    valores_xl.append(valores_xr[ultima_posicion])
                    funcion_Fxl.append(funcion_Fxr[ultima_posicion])
                    valores_xu.append(valores_xu[ultima_posicion])
                    funcion_Fxu.append(funcion_Fxu[ultima_posicion])
                    valores_xr.append(valores_xu[nueva_posicion] - (
                            (funcion_Fxu[nueva_posicion] *
                             (valores_xl[nueva_posicion] - valores_xu[nueva_posicion])) /
                            (funcion_Fxl[nueva_posicion] - funcion_Fxu[nueva_posicion])))
                    funcion_Fxr.append(funcion.subs(x, valores_xr[nueva_posicion]))
                    error.append(abs((valores_xr[nueva_posicion] - valores_xr[ultima_posicion]) /
                                     (valores_xr[nueva_posicion])) * 100)
                    print("{}\t|\t{}\t|\t{}\t|\t{}\t|\t{}\t|\t{}\t|\t{}".format(round(valores_xl[nueva_posicion], 4),
                                                                                round(valores_xu[nueva_posicion], 4),
                                                                                round(funcion_Fxl[nueva_posicion], 4),
                                                                                round(funcion_Fxu[nueva_posicion], 4),
                                                                                round(valores_xr[nueva_posicion], 4),
                                                                                round(funcion_Fxr[nueva_posicion], 4),
                                                                                round(error[nueva_posicion], 4)))
                elif funcion_Fxu[ultima_posicion] > 0:
                    valores_xu.append(valores_xr[ultima_posicion])
                    funcion_Fxu.append(funcion_Fxr[ultima_posicion])
                    valores_xl.append(valores_xl[ultima_posicion])
                    funcion_Fxl.append(funcion_Fxl[ultima_posicion])
                    valores_xr.append(valores_xu[nueva_posicion] - (
                            (funcion_Fxu[nueva_posicion] *
                             (valores_xl[nueva_posicion] - valores_xu[nueva_posicion])) /
                            (funcion_Fxl[nueva_posicion] - funcion_Fxu[nueva_posicion])))
                    funcion_Fxr.append(funcion.subs(x, valores_xr[nueva_posicion]))
                    error.append(abs((valores_xr[nueva_posicion] - valores_xr[ultima_posicion]) /
                                     (valores_xr[nueva_posicion])) * 100)
                    print("{}\t|\t{}\t|\t{}\t|\t{}\t|\t{}\t|\t{}\t|\t{}".format(round(valores_xl[nueva_posicion], 4),
                                                                                round(valores_xu[nueva_posicion], 4),
                                                                                round(funcion_Fxl[nueva_posicion], 4),
                                                                                round(funcion_Fxu[nueva_posicion], 4),
                                                                                round(valores_xr[nueva_posicion], 4),
                                                                                round(funcion_Fxr[nueva_posicion], 4),
                                                                                round(error[nueva_posicion], 4)))
        if abs((valores_xr[nueva_posicion] - valores_xr[ultima_posicion]) /
               (valores_xr[nueva_posicion])) * 100 <= error_input:
            print("El valor de x es: ", round(valores_xr[nueva_posicion], 4))
            break


funcion_biseccion_falsa(funcion_buena)
