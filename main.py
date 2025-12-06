"""
Демонстрація роботи алгоритмів сортування та функції merge_k_lists.
"""

from assignment import (
    compare_algorithms,
    insertion_sort,
    merge_k_lists,
    merge_sort,
    print_results,
    timsort_sort,
)


def demo_basic_sorting():
    """Демонстрація базових алгоритмів сортування."""

    # Тестовий масив
    test_array = [64, 34, 25, 12, 22, 11, 90, 5]
    print(f"\nВихідний масив: {test_array}")

    # Insertion Sort
    insertion_result = insertion_sort(test_array.copy())
    print(f"Insertion Sort:  {insertion_result}")

    # Merge Sort
    merge_result = merge_sort(test_array.copy())
    print(f"Merge Sort:      {merge_result}")

    # Timsort
    timsort_result = timsort_sort(test_array.copy())
    print(f"Timsort (sorted): {timsort_result}")

    # Перевірка коректності
    expected = sorted(test_array)
    assert insertion_result == expected, "Insertion Sort некоректний"
    assert merge_result == expected, "Merge Sort некоректний"
    assert timsort_result == expected, "Timsort некоректний"


def demo_merge_k_lists():
    """Демонстрація функції merge_k_lists."""
    print("\n" + "=" * 80)
    print("ДЕМОНСТРАЦІЯ ФУНКЦІЇ merge_k_lists")
    print("=" * 80)

    # Приклад з завдання
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    print(f"\nВхідні відсортовані списки: {lists}")

    merged_list = merge_k_lists(lists)
    print(f"Відсортований список: {merged_list}")

    expected = [1, 1, 2, 3, 4, 4, 5, 6]
    assert merged_list == expected, f"Очікувано {expected}, отримано {merged_list}"


def demo_performance_comparison():
    """Демонстрація порівняльного аналізу продуктивності."""
    print("\nТестування на різних розмірах масивів...")

    test_sizes = [100, 500, 1000]

    results = compare_algorithms(test_sizes, number=1)
    print_results(results)


def main():
    print("\n" + "=" * 80)
    print("ДЕМОНСТРАЦІЯ РОБОТИ АЛГОРИТМІВ СОРТУВАННЯ")
    print("=" * 80)

    # Демонстрація базових алгоритмів
    demo_basic_sorting()

    # Демонстрація порівняльного аналізу
    demo_performance_comparison()

    # Демонстрація функції merge_k_lists
    demo_merge_k_lists()


if __name__ == "__main__":
    main()
