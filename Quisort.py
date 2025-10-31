import random
import matplotlib.pyplot as plt



def visualize(array, highlight=None):
    plt.clf()  # Limpiar el gráfico anterior
    # Configuración del gráfico para un estilo más minimalista
    plt.bar(range(len(array)), array, color="lightgray", edgecolor="black")  # Barras en gris claro
    if highlight is not None:
        for index in highlight:  # Iterar sobre la lista de elementos a resaltar
            plt.bar(index, array[index], color="hotpink", edgecolor="black")  # Resaltar cada barra específica
    plt.xticks(range(len(array)), array, fontsize=10)  # Mostrar los valores del arreglo en el eje x
    plt.yticks(fontsize=10)
    plt.ylim(0, max(array) + 2)  # Ajustar el límite del eje Y
    plt.pause(0.5)  # Pausa para visualizar el gráfico en tiempo real
    plt.draw()


# Función QuickSort con visualización
def quickSort(arr, left, right):
    if left < right:
        l, r = left, right
        pivot = arr[left]

        while l < r:
            while l < r and arr[r] >= pivot:
                r -= 1
            arr[l] = arr[r]
            visualize(arr, highlight=[l, r])  # Pasar lista de índices a resaltar

            while l < r and arr[l] <= pivot:
                l += 1
            arr[r] = arr[l]
            visualize(arr, highlight=[l, r])  # Pasar lista de índices a resaltar

        arr[l] = pivot
        visualize(arr, highlight=[l])  # Resaltar solo el pivote

        # Ordenar subarreglos recursivamente
        quickSort(arr, left, l - 1)
        quickSort(arr, l + 1, right)


# Inicializar arreglo aleatorio
n = 15
array = [random.randint(1, 20) for _ in range(n)]

# Configurar visualización
plt.ion()  # Activar modo interactivo para graficar
plt.figure(figsize=(8, 4))  # Tamaño del gráfico
visualize(array)

print(f"Original array: {array}")

# Ejecutar Quicksort con visualización
quickSort(array, 0, len(array) - 1)

print(f"Sorted array: {array}")

plt.ioff()  # Desactivar modo interactivo
plt.show()  # Mostrar el gráfico final
