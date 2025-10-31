import random
import matplotlib.pyplot as plt

def visualizar(arreglo, resaltar=None):
    plt.clf()
    plt.bar(range(len(arreglo)), arreglo, color="lightgray", edgecolor="black")
    if resaltar is not None:
        for indice in resaltar:
            plt.bar(indice, arreglo[indice], color="red", edgecolor="black")
    plt.xticks(range(len(arreglo)), arreglo, fontsize=10)
    plt.yticks(fontsize=10)
    plt.ylim(0, max(arreglo) + 2)
    plt.pause(0.5)
    plt.draw()

def quickSort(arreglo, izquierda, derecha):
    if izquierda < derecha:
        l, r = izquierda, derecha
        pivote = arreglo[izquierda]
        while l < r:
            while l < r and arreglo[r] >= pivote:
                r -= 1
            arreglo[l] = arreglo[r]
            visualizar(arreglo, resaltar=[l, r])

            while l < r and arreglo[l] <= pivote:
                l += 1
            arreglo[r] = arreglo[l]
            visualizar(arreglo, resaltar=[l, r])

        arreglo[l] = pivote
        visualizar(arreglo, resaltar=[l])
        quickSort(arreglo, izquierda, l - 1)
        quickSort(arreglo, l + 1, derecha)

n = 15
arreglo = [random.randint(1, 20) for _ in range(n)]
plt.ion()
plt.figure(figsize=(8, 4))
visualizar(arreglo)
print(f"Arreglo original: {arreglo}")
quickSort(arreglo, 0, len(arreglo) - 1)
print(f"Arreglo ordenado: {arreglo}")
plt.ioff()
plt.show()
