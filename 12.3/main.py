import os

ru_en = {}

with open("en-ru.txt", "r", encoding = "utf-8") as file:
    for line in file:
        line = line.strip()
        line = line.replace("-", "-")
        if not line or "-" not in line:
            continue
        en_p, ru_p = line.split("-", 1)
        en_w = en_p.strip()
        ru_w = [word.strip() for word in ru_p.split(",")]

        for ru_word in ru_w:
            if ru_word not in ru_en:
                ru_en[ru_word] = []
            if en_w not in ru_en[ru_word]:
                ru_en[ru_word].append(en_w)

sorted_ru = sorted(ru_en.keys())

with open("ru-en.txt", "w", encoding = "utf-8") as file:
    for ru_word in sorted_ru:
        en_w_sorted = ", ".join(ru_en[ru_word])
        file.write(f"{ru_word} - {en_w_sorted}\n")