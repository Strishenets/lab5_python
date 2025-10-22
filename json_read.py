# Програма 3: читання JSON з кириличними літерами

import json

try:
    with open("people.json", "r", encoding="utf-8") as f:
        data = json.load(f)
        print("Вміст файлу people.json:\n")
        for surname, info in data.items():
            print(f"{surname}: {info[0]} {info[1]}, {info[2]} р.н.")
except FileNotFoundError:
    print("Файл people.json не знайдено. Спочатку запустіть програму запису.")