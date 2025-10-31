# Implementación de Algoritmos Fundamentales en Python

Este repositorio contiene una colección de algoritmos clásicos de métodos numéricos, álgebra lineal y ordenamiento, programados desde cero en Python con fines de aprendizaje y demostración.

El objetivo es ilustrar la lógica fundamental detrás de cada método, utilizando librerías como `SymPy` para la manipulación simbólica y `Matplotlib` para la visualización.

## Algoritmos Incluidos

### 1. Métodos Numéricos y Álgebra Lineal

* **Solución de Sistemas de Ecuaciones:**
    * `Jacobi_sistemas_ecuaciones.py`: Método iterativo de Jacobi.
    * `Gausse-Seidel.py`: Método iterativo de Gauss-Seidel.
    * `Gauss-Jordan.py`: Implementación del método de Gauss-Jordan.
* **Búsqueda de Raíces:**
    * `Biseccion.py`: Método de Bisección.
    * `Biseccion_falsa.py`: Método de Falsa Posición.
    * `Secante.py` y `Secante_modificada.py`: Método de la Secante.
* **Integración e Interpolación:**
    * `Metodo-Trapecio.py`: Integración por la Regla del Trapecio.
    * `Metodo-Simpson.py`: Integración por las Reglas de Simpson 1/3 y 3/8.
    * `Lagrange.py`: Interpolación por Polinomio de Lagrange (con gráfica).
* **Regresión:**
    * `Regresion_lineal_multiple.py`: Regresión lineal múltiple por mínimos cuadrados.
    * `Regresion_lineal_seidel.py`: Regresión lineal usando el método de Seidel.

### 2. Algoritmos de Ordenamiento

* **Quicksort:**
    * `Quiksort_Algoritmo.py`: Implementación de Quicksort con visualización paso-a-paso usando `matplotlib`.
* **Stooge Sort:**
    * `Algoritmo_stooge_sort.py`: Implementación del algoritmo de ordenamiento recursivo Stooge Sort.

## Cómo Usarlo

Cada archivo `.py` es un script independiente que se puede ejecutar directamente.

1.  Clona este repositorio:
    ```bash
    git clone [https://github.com/TuUsuario/python-algoritmos-fundamentales.git](https://github.com/TuUsuario/python-algoritmos-fundamentales.git)
    cd python-algoritmos-fundamentales
    ```

2.  Instala las dependencias:
    ```bash
    pip install -r requirements.txt
    ```

3.  Ejecuta el script que desees:
    ```bash
    python Lagrange.py
    ```

## Requerimientos

Las librerías necesarias están listadas en el archivo `requirements.txt`:
* `numpy`
* `sympy`
* `matplotlib`
