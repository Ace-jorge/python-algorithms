import sympy as sp


def ingresar_ecuacion():
    ecuacion_str = input("Ingrese la ecuación: ")
    partes = ecuacion_str.split('=')
    lado_izquierdo = partes[0].strip()
    lado_derecho = partes[1].strip()
    ecuacion = sp.Eq(sp.sympify(lado_izquierdo), sp.sympify(lado_derecho))
    return ecuacion


def no_repetir_codigo(sistema_de_ecuaciones, valores_x, icognitas_x):
    iter = 1
    error = float(input("Introduce el error para resolver el sistema de ecuaciones: "))
    romper_bucle = False
    valores_de_x_copia = valores_x.copy()
    while True:
        cont = 0
        valores_de_x_list_anterior = list(valores_x.values())
        for i in range(len(sistema_de_ecuaciones)):
            valores_de_x_copia[icognitas_x[i]] = sistema_de_ecuaciones[i].subs(valores_x)
            valores_x = valores_de_x_copia.copy()
        valores_de_x_list_copia = list(valores_de_x_copia.values())
        valores_de_x_list = list(valores_x.values())
        if iter == 1:
            print("I", end='\t')
            for i in range(len(icognitas_x)):
                print("{}".format(icognitas_x[i]), end='\t\t\t')
        print("\n{}".format(iter), end="\t")
        iter += 1
        for i in range(len(valores_x)):
            print(valores_de_x_list[i], end="\t")

        for i in range(len(sistema_de_ecuaciones)):
            if abs(1 - (valores_de_x_list_anterior[i] / valores_de_x_list_copia[i])) <= error:
                cont += 1
                if cont >= len(sistema_de_ecuaciones):
                    romper_bucle = True
        if romper_bucle:
            break


def Seidel():
    sistema_de_ecuaciones = []
    valores_x = {}
    ecuaciones_ordenadas_desp = []
    ecuaciones_ordenadas = []
    duplicado = False
    icognitas_x = []
    num_x = 1
    num_ecuaciones = int(input("Ingrese el numero de ecuaciones que tiene su sistema: "))
    print("Las icognitas solo pueden ir con x_1,x_2,x_2 ... x_n")
    for i in range(num_ecuaciones):
        sistema_de_ecuaciones.append(ingresar_ecuacion())
        x_num_x = sp.symbols('x_{}'.format(num_x))
        icognitas_x.append(x_num_x)
        num_x += 1
        valores_x[icognitas_x[i]] = 0
    for i in range(len(sistema_de_ecuaciones)):
        ecuaciones_ordenadas_reciclaje = sorted(sistema_de_ecuaciones, key=lambda ecuacion:
        abs(ecuacion.args[0].as_coefficients_dict()[icognitas_x[i]]), reverse=True)
        ecuaciones_ordenadas.append(ecuaciones_ordenadas_reciclaje[0])
        ecuaciones_ordenadas_desp.append(sp.solve(ecuaciones_ordenadas[i], icognitas_x[i])[0])
    for elemento in ecuaciones_ordenadas:
        if ecuaciones_ordenadas.count(elemento) > 1:
            duplicado = True

    if duplicado is False:
        print("Ecuaciones despejadas")
        for i in range(len(ecuaciones_ordenadas_desp)):
            print("{}".format(ecuaciones_ordenadas_desp[i]))
        no_repetir_codigo(ecuaciones_ordenadas_desp, valores_x, icognitas_x)
    else:
        print("Ecuaciones despejadas")
        ecuaciones_sin_ordenadar_desp = []
        for i in range(len(sistema_de_ecuaciones)):
            ecuaciones_sin_ordenadar_desp.append(sp.solve(sistema_de_ecuaciones[i], icognitas_x[i])[0])
            print("{}".format(ecuaciones_sin_ordenadar_desp[i]))
        no_repetir_codigo(ecuaciones_sin_ordenadar_desp, valores_x, icognitas_x)


Seidel()
