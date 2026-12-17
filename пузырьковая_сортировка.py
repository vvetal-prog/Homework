# -*- coding: utf-8 -*-
"""
Лабораторная работа: «Пузырьковая сортировка: от базовой версии к инженерной».

Один запуск файла воспроизводит:
  * генерацию данных A-E ровно по методичке (seed = 42);
  * самопроверку всех реализаций (результат сравнивается со sorted());
  * таблицу Части 1 (базовая версия: сравнения, обмены, время, ожидание);
  * таблицы Части 2 для четырёх модификаций (базовая vs доработанная).

Внутри bubble_sort()/её модификаций НЕ используются sorted, .sort и другие
готовые сортировки: только циклы и сравнения. sorted() применяется лишь
в самопроверке и при генерации наборов B, C, D — как требует методичка.
"""

import random
import time

N = 5000


# --------------------------------------------------------------------------
# Часть 0. Исходные данные (ровно как в методичке, seed = 42)
# --------------------------------------------------------------------------

def make_data():
    random.seed(42)  # фиксированный seed — данные одинаковые у всех
    base = [random.randint(0, 9999) for _ in range(N)]
    data = {
        "A_random": base,                                # случайные
        "B_sorted": sorted(base),                        # по возрастанию
        "C_reverse": sorted(base, reverse=True),         # по убыванию
        "D_nearly": None,                                # почти отсортированные
        "E_dups": [random.randint(0, 49) for _ in range(N)],  # 50 уникальных
    }

    # Набор D: отсортированный массив + 50 случайных перестановок соседних пар
    d = sorted(base)
    for _ in range(50):
        i = random.randint(0, len(d) - 2)
        d[i], d[i + 1] = d[i + 1], d[i]
    data["D_nearly"] = d
    return data


# --------------------------------------------------------------------------
# Часть 1. Базовая пузырьковая сортировка
# --------------------------------------------------------------------------

def bubble_sort(a):
    """Базовая версия. Возвращает (отсортированная копия, сравнения, обмены)."""
    arr = a.copy()          # исходный список не меняем
    n = len(arr)
    cmp_count = 0
    swap_count = 0

    for i in range(n - 1):                 # n-1 проход
        for j in range(n - 1 - i):         # хвост уже отсортирован
            cmp_count += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swap_count += 1

    return arr, cmp_count, swap_count


# --------------------------------------------------------------------------
# Часть 2. Модификации
# --------------------------------------------------------------------------

def bubble_sort_early(a):
    """Модификация 1: флаг раннего выхода (нет обменов за проход — стоп)."""
    arr = a.copy()
    n = len(arr)
    cmp_count = 0
    swap_count = 0

    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            cmp_count += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swap_count += 1
                swapped = True
        if not swapped:
            break

    return arr, cmp_count, swap_count


def bubble_sort_bound(a):
    """Модификация 2: граница последнего обмена (правый хвост уже на месте)."""
    arr = a.copy()
    n = len(arr)
    cmp_count = 0
    swap_count = 0

    end = n - 1
    while end > 0:
        last_swap = 0
        for j in range(end):
            cmp_count += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swap_count += 1
                last_swap = j
        end = last_swap          # всё, что правее, уже отсортировано

    return arr, cmp_count, swap_count


def cocktail_sort(a):
    """Модификация 3: шейкерная сортировка (проходы в обе стороны)."""
    arr = a.copy()
    n = len(arr)
    cmp_count = 0
    swap_count = 0

    left = 0
    right = n - 1
    while left < right:
        swapped = False

        for j in range(left, right):            # слева направо
            cmp_count += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swap_count += 1
                swapped = True
        right -= 1

        for j in range(right, left, -1):        # справа налево
            cmp_count += 1
            if arr[j - 1] > arr[j]:
                arr[j - 1], arr[j] = arr[j], arr[j - 1]
                swap_count += 1
                swapped = True
        left += 1

        if not swapped:
            break

    return arr, cmp_count, swap_count


def counting_sort(a):
    """Модификация 4: сортировка подсчётом (для малого числа уникальных).

    Возвращает (результат, сравнения = 0, пересылки = n).
    Сравнений элементов здесь нет вообще — только подсчёт и раскладка.
    """
    n = len(a)
    if n == 0:
        return [], 0, 0

    lo = a[0]
    hi = a[0]
    for x in a:
        if x < lo:
            lo = x
        if x > hi:
            hi = x

    counts = [0] * (hi - lo + 1)
    for x in a:
        counts[x - lo] += 1

    result = []
    for value in range(hi - lo + 1):
        c = counts[value]
        for _ in range(c):
            result.append(value + lo)

    return result, 0, n


# --------------------------------------------------------------------------
# Вспомогательные функции вывода
# --------------------------------------------------------------------------

def timed(func, data):
    """Запускает сортировку на копии и возвращает (время, cmp, swap, результат)."""
    start = time.perf_counter()
    result, cmp_count, swap_count = func(data)
    elapsed = time.perf_counter() - start
    return elapsed, cmp_count, swap_count, result


def self_check(data, funcs):
    """Проверяет корректность всех реализаций (sorted здесь разрешён)."""
    print("=" * 78)
    print("САМОПРОВЕРКА: результат каждой сортировки должен совпасть с sorted()")
    print("=" * 78)
    ok_all = True
    for name, values in data.items():
        reference = sorted(values)
        for func in funcs:
            result = func(values)[0]
            ok = result == reference
            ok_all = ok_all and ok
            print("  {:10s} {:24s} {}".format(name, func.__name__,
                                              "OK" if ok else "ОШИБКА"))
    print("  Итог самопроверки:", "всё верно" if ok_all else "ЕСТЬ ОШИБКИ")
    print()
    return ok_all


def print_part1(base_results, expected_cmp):
    print("=" * 78)
    print("ЧАСТЬ 1. БАЗОВАЯ ПУЗЫРЬКОВАЯ СОРТИРОВКА")
    print("=" * 78)
    print("  {:<10s} {:>12s} {:>10s} {:>10s} {:>9s}".format(
        "набор", "сравнения", "обмены", "время, с", "ожидание"))
    for name, (elapsed, cmp_count, swap_count, _) in base_results.items():
        print("  {:<10s} {:>12d} {:>10d} {:>10.3f} {:>9s}".format(
            name, cmp_count, swap_count, elapsed,
            "да" if cmp_count == expected_cmp else "нет"))
    print()
    print("  Ожидаемое число сравнений (наивная версия): n(n-1)/2")
    print("  n = {}, n(n-1)/2 = {:,}".format(N, expected_cmp))
    print("  Вывод: число сравнений базовой версии НЕ зависит от данных.")
    print()


def print_modification(title, base_results, mod_results):
    print("=" * 78)
    print(title)
    print("=" * 78)
    print("  {:<10s} {:>24s} {:>24s} {:>22s} {:>9s}".format(
        "набор", "сравнения base -> mod", "обмены base -> mod",
        "время base -> mod, с", "ускорение"))
    for name in base_results:
        b_time, b_cmp, b_swap, _ = base_results[name]
        m_time, m_cmp, m_swap, _ = mod_results[name]
        speedup = b_time / m_time if m_time > 0 else float("inf")
        print("  {:<10s} {:>10d} -> {:<10d} {:>10d} -> {:<10d} "
              "{:>9.3f} -> {:<6.3f} {:>8.2f}x".format(
                  name, b_cmp, m_cmp, b_swap, m_swap,
                  b_time, m_time, speedup))
    print()


def main():
    print("Лабораторная работа: пузырьковая сортировка")
    print("Размер массивов n = {}, seed = 42".format(N))
    print()

    data = make_data()
    expected_cmp = N * (N - 1) // 2

    funcs = [bubble_sort, bubble_sort_early, bubble_sort_bound,
             cocktail_sort, counting_sort]
    self_check(data, funcs)

    # --- Часть 1: базовая версия ---
    base_results = {}
    for name, values in data.items():
        elapsed, cmp_count, swap_count, result = timed(bubble_sort, values)
        base_results[name] = (elapsed, cmp_count, swap_count, result)
    print_part1(base_results, expected_cmp)

    # --- Часть 2: модификации ---
    modifications = [
        ("МОДИФИКАЦИЯ 1: флаг раннего выхода", bubble_sort_early),
        ("МОДИФИКАЦИЯ 2: граница последнего обмена", bubble_sort_bound),
        ("МОДИФИКАЦИЯ 3: шейкерная сортировка", cocktail_sort),
        ("МОДИФИКАЦИЯ 4: сортировка подсчётом (для E)", counting_sort),
    ]

    for title, func in modifications:
        mod_results = {}
        for name, values in data.items():
            elapsed, cmp_count, swap_count, result = timed(func, values)
            mod_results[name] = (elapsed, cmp_count, swap_count, result)
            assert result == sorted(values), "ошибка в " + func.__name__
        print_modification(title, base_results, mod_results)

    print("=" * 78)
    print("Готово. В отчёт перенесите эти таблицы и ответы на вопросы.")
    print("=" * 78)


if __name__ == "__main__":
    main()
