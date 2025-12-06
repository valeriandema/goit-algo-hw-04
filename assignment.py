"""
Порівняльний аналіз алгоритмів сортування: insertion sort, merge sort та Timsort.
Використання timeit для емпіричного вимірювання продуктивності.
"""

import random
import timeit
from typing import Callable, List


def insertion_sort(lst: List[int]) -> List[int]:
    """
    Сортування вставками.
    """
    arr = lst.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def merge(left: List[int], right: List[int]) -> List[int]:
    """
    Об'єднання двох відсортованих списків в один відсортований.
    """
    merged = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    while left_index < len(left):
        merged.append(left[left_index])
        left_index += 1

    while right_index < len(right):
        merged.append(right[right_index])
        right_index += 1

    return merged


def merge_sort(arr: List[int]) -> List[int]:
    """
    Сортування злиттям.
    Складність: O(n log n).
    """
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    return merge(merge_sort(left_half), merge_sort(right_half))


def timsort_sort(arr: List[int]) -> List[int]:
    """
    Timsort - вбудований алгоритм Python (sorted).
    Гібридний алгоритм, що поєднує merge sort та insertion sort.
    """
    return sorted(arr)


def merge_k_lists(lists: List[List[int]]) -> List[int]:
    """
    Об'єднання k відсортованих списків в один відсортований список.
    """
    if not lists:
        return []

    if len(lists) == 1:
        return lists[0]

    # Рекурсивно об'єднуємо списки попарно
    mid = len(lists) // 2
    left_lists = lists[:mid]
    right_lists = lists[mid:]

    left_merged = merge_k_lists(left_lists)
    right_merged = merge_k_lists(right_lists)

    return merge(left_merged, right_merged)


def generate_test_data(size: int) -> List[int]:
    """
    Генерація тестових даних (випадкові дані).
    """
    return [random.randint(1, 10000) for _ in range(size)]


def measure_time(func: Callable, data: List[int], number: int = 1) -> float:
    """
    Вимірювання часу виконання функції сортування.
    """
    timer = timeit.Timer(stmt="func(data.copy())", globals={"func": func, "data": data})
    return timer.timeit(number=number)


def compare_algorithms(sizes: List[int], number: int = 1):
    """
    Порівняльний аналіз алгоритмів на випадкових наборах даних.
    """
    algorithms = {
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort,
        "Timsort (sorted)": timsort_sort,
    }

    results = {}

    for size in sizes:
        results[size] = {}
        test_data = generate_test_data(size).copy()

        for algo_name, algo_func in algorithms.items():
            # Вимірювання часу
            time_taken = measure_time(algo_func, test_data, number)
            results[size][algo_name] = time_taken

    return results


def print_results(results: dict):
    """
    Виведення результатів порівняльного аналізу.
    """
    print("\n" + "=" * 80)
    print("ПОРІВНЯЛЬНИЙ АНАЛІЗ АЛГОРИТМІВ СОРТУВАННЯ")
    print("=" * 80)

    for size in sorted(results.keys()):
        print(f"\nРозмір масиву: {size} елементів")
        print("-" * 80)
        print(f"{'Алгоритм':<25} {'Час виконання (сек)':<20}")
        print("-" * 80)

        times = {}
        for algo_name, time_result in results[size].items():
            if isinstance(time_result, (int, float)):
                times[algo_name] = time_result
                print(f"{algo_name:<25} {time_result:<20.6f}")
            else:
                print(f"{algo_name:<25} {time_result}")

        if times:
            fastest = min(times, key=times.get)
            fastest_time = times[fastest]
            print(f"\nНайшвидший: {fastest} ({fastest_time:.6f} сек)")

            if len(times) > 1:
                print("\nВідносна швидкість (порівняно з найшвидшим):")
                for algo_name, time_val in sorted(times.items(), key=lambda x: x[1]):
                    if algo_name == fastest:
                        print(f"  {algo_name}: базовий (найшвидший)")
                    elif time_val > 0 and fastest_time > 0:
                        ratio = time_val / fastest_time
                        print(
                            f"  {algo_name}: {ratio:.2f}x {'повільніше' if ratio > 1 else 'швидше'}"
                        )


if __name__ == "__main__":
    # Різні розміри масивів для тестування
    test_sizes = [100, 500, 1000]

    # Виконання порівняльного аналізу
    print("Запуск порівняльного аналізу...")

    results = compare_algorithms(test_sizes, number=1)
    print_results(results)
