import time
import random

# Fuerza bruta
def max_subarray_bruteforce(arr):
    max_sum = float('-inf')
    n = len(arr)

    for i in range(n):
        current_sum = 0
        for j in range(i, n):
            current_sum += arr[j]
            max_sum = max(max_sum, current_sum)

    return max_sum

#  Kadane's
def max_subarray_kadane(arr):
    max_current = max_global = arr[0]

    for i in range(1, len(arr)):
        max_current = max(arr[i], max_current + arr[i])
        if max_current > max_global:
            max_global = max_current

    return max_global

# Comparación de tiempos de los 2 algoritmos
def comparar_algoritmos():
    tamaños = [10, 100, 500, 1000, 5000]
    print(f"{'Tamaño':<10}{'Brute Force (s)':<20}{'Kadane (s)':<15}{'Resultado Igual?'}")
    print("-" * 65)

    for n in tamaños:
        arr = [random.randint(-50, 50) for _ in range(n)]

# Fuerza bruta
        inicio = time.perf_counter()
        res_brute = max_subarray_bruteforce(arr)
        fin = time.perf_counter()
        tiempo_brute = fin - inicio

 # Kadane
        inicio = time.perf_counter()
        res_kadane = max_subarray_kadane(arr)
        fin = time.perf_counter()
        tiempo_kadane = fin - inicio

        print(f"{n:<10}{tiempo_brute:<20.6f}{tiempo_kadane:<15.6f}{res_brute == res_kadane}")

if __name__ == "__main__":
    comparar_algoritmos()
