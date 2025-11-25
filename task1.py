import timeit
import random
import sys

# Збільшуємо ліміт рекурсії для Merge Sort на великих масивах, якщо потрібно
sys.setrecursionlimit(20000)

# ---------------------------------------------------------
# 1. Реалізація Сортування Вставками (Insertion Sort)
# Складність: O(N^2)
# ---------------------------------------------------------
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# ---------------------------------------------------------
# 2. Реалізація Сортування Злиттям (Merge Sort)
# Складність: O(N log N)
# ---------------------------------------------------------
def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]

        merge_sort(L)
        merge_sort(R)

        i = j = k = 0

        # Злиття тимчасових масивів
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1

        # Перевірка на наявність залишків
        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1

        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1
    return arr

# ---------------------------------------------------------
# 3. Обгортка для Timsort (Вбудований sorted)
# Складність: O(N log N) середній, O(N) кращий
# ---------------------------------------------------------
def timsort_wrapper(arr):
    return sorted(arr)

# ---------------------------------------------------------
# Функція тестування
# ---------------------------------------------------------
def benchmark_algorithms():
    sizes = [100, 1000, 5000] # Розміри масивів для тестування
    # Примітка: для Insertion Sort 10,000+ елементів займе дуже багато часу

    print(f"{'Size':<10} | {'Type':<10} | {'Insertion (s)':<15} | {'Merge (s)':<15} | {'Timsort (s)':<15}")
    print("-" * 75)

    for size in sizes:
        # Генерація даних
        data_random = [random.randint(0, size) for _ in range(size)]
        data_sorted = list(range(size))
        data_reverse = list(range(size, 0, -1))

        scenarios = {
            "Random": data_random,
            "Sorted": data_sorted,
            "Reverse": data_reverse
        }

        for name, data in scenarios.items():
            # Копіюємо дані, щоб сортування не впливало на наступні тести
            t_insert = timeit.timeit(lambda: insertion_sort(data.copy()), number=1)
            t_merge = timeit.timeit(lambda: merge_sort(data.copy()), number=1)
            t_tims = timeit.timeit(lambda: timsort_wrapper(data.copy()), number=1)

            print(f"{size:<10} | {name:<10} | {t_insert:<15.6f} | {t_merge:<15.6f} | {t_tims:<15.6f}")
        print("-" * 75)

if __name__ == "__main__":
    print("Запуск емпіричного порівняння алгоритмів сортування...\n")
    benchmark_algorithms()