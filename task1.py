#!/usr/bin/env python3
import sys
import random
import os

def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def main():
    # Получаем значение из аргументов или переменной окружения
    if len(sys.argv) == 2:
        search_value = int(sys.argv[1])
    elif os.getenv('SEARCH_VALUE'):
        search_value = int(os.getenv('SEARCH_VALUE'))
    else:
        print("Error: provide search value as argument or SEARCH_VALUE env variable")
        print("Usage: python task1.py <value>")
        sys.exit(1)
    
    # Генерация случайного отсортированного массива из 100 чисел
    random.seed(42)  # Для воспроизводимости результатов
    arr = sorted([random.randint(1, 1000) for _ in range(100)])
    
    print("=" * 50)
    print("BINARY SEARCH PROGRAM")
    print("=" * 50)
    print(f"Array size: {len(arr)} elements")
    print(f"Search value: {search_value}")
    print("-" * 50)
    
    # Выполнение бинарного поиска
    result_index = binary_search(arr, search_value)
    
    # Вывод результатов
    if result_index != -1:
        print(f"✓ Value {search_value} found in array!")
        print(f"  Element index: {result_index}")
        print(f"  Check: arr[{result_index}] = {arr[result_index]}")
        return 0
    else:
        print(f"✗ Value {search_value} not found in array")
        return 1

if __name__ == "__main__":
    main()