def gauss_jordan(matriz):
    filas = len(matriz)
    columnas = len(matriz[0])
    for i in range(filas):
        pivote = matriz[i][i]
        if pivote != 0:
            for j in range(columnas):
                matriz[i][j] /= pivote
        else:
            continue
        for j in range(filas):
            if i != j:
                factor = matriz[j][i]
                for k in range(columnas):
                    matriz[j][k] -= factor * matriz[i][k]
    return matriz
def input_matrix():
    filas = int(input("Ingrese el número de ecuaciones: "))
    columnas = filas + 1
    matriz = []
    for i in range(filas):
        fila = []
        for j in range(columnas):
            elemento = float(input(f"Ingrese x{j + 1} de la ecuación {i + 1}: "))
            fila.append(elemento)
        matriz.append(fila)
    return matriz
def get_solution(matriz):
    solucion = []
    for fila in matriz:
        solucion.append(fila[-1])
    return solucion
matriz = input_matrix()
print("\nMatriz ingresada:")
for fila in matriz:
    print(fila)
resultado = gauss_jordan(matriz)
solucion = get_solution(resultado)
print("\nSolución del sistema:")
for i, sol in enumerate(solucion):
    print(f"x{i + 1} = {sol}")