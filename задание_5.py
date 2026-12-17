# -*- coding: utf-8 -*-
"""5. Профиль студента."""

student = {"name": "Аня", "group": "ИВТ-21"}

print(student["name"])                          # имя по ключу
print(student.get("age", "не указан"))          # возраст с умолчанием
print("group" in student)                       # проверка ключа
