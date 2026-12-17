# -*- coding: utf-8 -*-
"""7. Частота слов."""

text = "москва казань москва"
words = text.split()

freq = {}
for word in words:
    freq[word] = freq.get(word, 0) + 1   # считаем частоту через get()

for word, count in freq.items():         # порядок первого появления
    print(word, count)
