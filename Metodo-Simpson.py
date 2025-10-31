import sympy as sp

valores_x_i = []
sustituidas_en_funcion = []
funcion_input = input("Introduce la funcion: ")
funcion = sp.sympify(funcion_input)
a_input = input("Introduce el valor de a: ")
b_input = input("Introduce el valor de b: ")
a_valor = sp.sympify(a_input).evalf()
b_valor = sp.sympify(b_input).evalf()
option = int(input("¿Quieres 1/3 o 3/8? (1/3=1) (3/8=2)"))
if option == 1:
    sub_intervalos = input("¿Quieres dividr en mas de 2 subintervalos? (S/N)\n")
    if sub_intervalos == 'N':
        x, a, b = sp.symbols('x a b')
        funcion_eval_a = funcion.subs(x, a_valor)
        funcion_eval_b = funcion.subs(x, b_valor)
        h = (b_valor - a_valor) / 2
        funcion_eval_ab_2 = funcion.subs(x, h)
        simpson_simple_1 = (h / 3) * (funcion_eval_a + 4 * funcion_eval_ab_2 + funcion_eval_b)
        resultado_simple_1 = simpson_simple_1.subs({a: a_valor, b: b_valor})
        print("El resultado es: {}".format(resultado_simple_1))
    else:
        x = sp.symbols('x')
        n = int(input("Nota: Solo numero par\nPor cuantos subintervalos quieres dividr: "))
        h = (b_valor - a_valor) / n
        sum_x_impar = 0
        sum_x_par = 0
        for i in range(n + 1):
            if i == 0:
                sustituidas_en_funcion.append(funcion.subs(x, a_valor))
                valores_x_i.append(a_valor)
            elif n > i > 0:
                valores_x_i.append(valores_x_i[i - 1] + h)
                sustituidas_en_funcion.append(funcion.subs(x, valores_x_i[i]))
                if i % 2 == 0:
                    sum_x_par += sustituidas_en_funcion[i]
                else:
                    sum_x_impar += sustituidas_en_funcion[i]
            elif i == n:
                sustituidas_en_funcion.append(funcion.subs(x, b_valor))
                valores_x_i.append(b_valor)
            print("{}\t|\t{}".format(valores_x_i[i], sustituidas_en_funcion[i]))
        resultado_compuesto_1 = (h / 3) * (
                    sustituidas_en_funcion[0] + 4 * (sum_x_impar) + 2 * (sum_x_par) + sustituidas_en_funcion[n])
        print("El resultado es: {}".format(resultado_compuesto_1))
else:
    sub_intervalos = input("¿Quieres dividr en mas de 2 subintervalos? (S/N)\n")
    if sub_intervalos == 'N':
        x, a, b = sp.symbols('x a b')
        funcion_eval_a = funcion.subs(x, a_valor)
        funcion_eval_b = funcion.subs(x, b_valor)
        h = (b_valor - a_valor) / 3
        funcion_eval_ab_2 = funcion.subs(x, a_valor + h)
        funcion_eval_ab_3 = funcion.subs(x, a_valor + h + h)
        simpson_simple_2 = ((3/8) * (h)) * (funcion_eval_a + 3 * funcion_eval_ab_2 + 3 * funcion_eval_ab_3 +
                                           funcion_eval_b)
        resultado_simple_2 = simpson_simple_2.subs({a: a_valor, b: b_valor})
        print("El resultado es: {}".format(resultado_simple_2))
    else:
        x = sp.symbols('x')
        n = int(input("Nota: Solo impar\nPor cuantos subintervalos quieres dividr: "))
        h  = (b_valor - a_valor) / n
        i_1 = 1
        i_2 = 2
        i_3 = 3
        sum_x_1 = 0
        sum_x_2 = 0
        sum_x_3 = 0
        for i in range(n + 1):
            if i == 0:
                sustituidas_en_funcion.append(funcion.subs(x, a_valor))
                valores_x_i.append(a_valor)
            elif n > i > 0:
                c = valores_x_i[i - 1] + h
                valores_x_i.append(valores_x_i[i - 1] + h)
                sustituidas_en_funcion.append(funcion.subs(x, valores_x_i[i]))
                if i == i_1:
                    sum_x_1 += sustituidas_en_funcion[i]
                    i_1 += 3
                elif i == i_2:
                    sum_x_2 += sustituidas_en_funcion[i]
                    i_2 += 3
                elif i == i_3:
                    sum_x_3 += sustituidas_en_funcion[i]
                    i_3 += 3
            elif i == n:
                sustituidas_en_funcion.append(funcion.subs(x, b_valor))
                valores_x_i.append(b_valor)
            print("{}\t|\t{}".format(valores_x_i[i], sustituidas_en_funcion[i]))
        resultado_compuesto_2 = ((3/8) * (h)) * (
                sustituidas_en_funcion[0] + 3 * (sum_x_1) + 3 * (sum_x_2) + 2 * (sum_x_3) + sustituidas_en_funcion[n])
        print("El resultado es: {}".format(resultado_compuesto_2))
