import math

print("---БИНАРНЫЙ ПОИСК---")
min_var = int(input("Введите нижнюю границу диапазона: "))
max_var = int(input("Введите верхнюю границу диапазона: "))
var = int(input("Введите искомое число: "))

print(f"Диапазон поиска: от {min_var} до {max_var}. Искомое число: {var}")
mid = 0
steps = 0  # Начинаем с 0, это проще и понятнее
choice = "Число найдено!"
n = max_var - min_var + 1

if var < min_var or var > max_var:
    print("Ошибка: Искомое число не входит в указанный диапазон!")
    exit()
if (min_var + max_var)//2 == var:
    steps += 1
    mid = (min_var + max_var)//2
    print(f"Итог: шаг {steps}, left={min_var}, right={max_var}, mid={mid}. {choice}")
    max_steps = math.ceil(math.log2(n+1))
    print(f"Теоретический максимум шагов: {max_steps}")
    exit()


max_steps = math.ceil(math.log2(n+1))
print(f"Теоретический максимум шагов: {max_steps}")

def binar(left, right, middle, d):
    if middle == d:
        return left, right, middle, "Число найдено!"
    elif middle < d:
        left = middle + 1
        middle = (left + right) // 2
        choice_ = "Ищем правее"
        if middle == d:
            choice_ = "Число найдено!"
        
    elif middle > d:
        right = middle - 1
        middle = (left + right) // 2
        choice_ = "Ищем левее"
        if middle == d:
            choice_ = "Число найдено!"
        
    return left, right, middle, choice_


while min_var <= max_var:
    if mid == var:
        choice = "Число найдено!"
        break
    steps += 1
    min_var, max_var, mid, choice = binar(min_var, max_var, mid, var)
    print(f"шаг: {steps}, left={min_var}, right={max_var}, mid={mid}, {choice}")

print("-" * 60)
print(f"Итог: шаг {steps}, left={min_var}, right={max_var}, mid={mid}. {choice}")