def task1(items):
    """1. Список покупок."""
    shopping = []                 
    for item in items:
        shopping.append(item)
    shopping.append("сыр")        
    shopping.insert(0, "вода")    
    shopping.remove("молоко")     

    print("Задача 1. Список покупок")
    print("  Итоговый список:", shopping)
    print("  Длина списка:", len(shopping))


task1(["хлеб", "молоко", "яйца"])