def stooge_sort(A, i, j):
    # Si el valor en A[i] es mayor que A[j], intercambiamos
    if A[i] > A[j]:
        A[i], A[j] = A[j], A[i]

    # Si el tamaño del subarreglo es mayor que 2, realizamos la recursión
    if (i + 1) >= j:
        return

    # Calculamos el valor de k como el tercio del tamaño del subarreglo
    k = (j - i + 1) // 3

    # Realizamos las tres llamadas recursivas
    stooge_sort(A, i, j - k)     # Ordenamos los dos tercios iniciales
    stooge_sort(A, i + k, j)     # Ordenamos los dos tercios finales
    stooge_sort(A, i, j - k)     # Ordenamos nuevamente los dos tercios iniciales

# Ejemplo de uso
arr = [5, 2, 9, 1, 3]
print("Arreglo original:", arr)

# Llamada a StoogeSort
stooge_sort(arr, 0, len(arr) - 1)

print("Arreglo ordenado:", arr)
