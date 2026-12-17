def task2(marks):
    """2. Средний балл (без sum())."""
    total = 0
    for mark in marks:
        total += mark
    average = total / len(marks)

    print("Задача 2. Средний балл")
    print("  Оценки:", marks)
    print("  Сумма:", total)
    print(f"Средний балл: {average:.2f}")

print("ЗАДАЧА 2")
task2([5, 4, 3, 5, 5, 4, 2])