# Програма 1: правильне сортування українських і англійських слів

# список із різними словами
words = [
    "English", "інформація", "android", "Windows", "Добрий день",
    "матриця", "актова зала", "біоресурси", "єдиний", "кава",
    "Їжак", "Історія", "єнот"
]

# функція для сортування
def uk_en_sort_key(word: str):
    first = word.strip()[0].lower()

    uk_letters = "аәбвгґдеєжзиіїйклмнопрстуфхцчшщьюяєїі"
    en_letters = "abcdefghijklmnopqrstuvwxyz"

    if first in uk_letters:
        group = 0
        index = uk_letters.index(first)
    elif first in en_letters:
        group = 1 
        index = en_letters.index(first)
    else:
        group = 2
        index = ord(first)
    return (group, index, word.lower())

print("Заданий список:")
print(words)

# сортуємо список за власним ключем
sorted_words = sorted(words, key=uk_en_sort_key)

print("\nВідсортований список:")
print(sorted_words)