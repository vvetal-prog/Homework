def task5_in_place(numbers):
    """5b. Циклический сдвиг вправо на месте, без нового списка."""
    last = numbers[-1]
    for i in range(len(numbers) - 1, 0, -1):
        numbers[i] = numbers[i - 1]
    numbers[0] = last

    print("Задача 5b. Сдвиг на месте")
    print("  Стало:", numbers)

task5_in_place([1, 2, 3, 4])