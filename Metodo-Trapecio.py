import sympy as sp

variables_x = []
valores_x = []
sustituciones_de_x = {}
funcion_input = input("Introduce la funcion: ")
funcion = sp.sympify(funcion_input)
a_input = input("Introduce el valor de a: ")
b_input = input("Introduce el valor de b: ")
a_valor = sp.sympify(a_input).evalf()
b_valor = sp.sympify(b_input).evalf()
sub_intervalos = input("¿Quieres dividr en subintervalos? (S/N)\n")
if sub_intervalos == 'N':
    x, a, b = sp.symbols('x a b')
    funcion_eval_a = funcion.subs(x, a_valor)
    funcion_eval_b = funcion.subs(x, b_valor)
    trapecio_simple = (b - a) * ((funcion_eval_a + funcion_eval_b) / 2)
    resultado = trapecio_simple.subs({a: a_valor, b: b_valor})
    print("El resultado es: {}".format(resultado))
else:
    x = sp.symbols('x')
    n = int(input("Por cuantos subintervalos quieres dividr: "))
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
    print("El resultado es: {}".format(resultado2))
