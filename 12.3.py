en_ru_dict = {}

with open('en-ru.txt', 'r', encoding='utf-8') as file:
    for line in file:
        line = line.strip()
        if not line: 
            continue
        
        if ' - ' in line:
            eng_part, rus_part = line.split(' - ', 1)
            eng_part = eng_part.strip()
            rus_part = rus_part.strip()
            
            russian_words = [w.strip() for w in rus_part.split(',')]
            
            for rus_word in russian_words:
                if rus_word in en_ru_dict:
                    if eng_part not in en_ru_dict[rus_word]:
                        en_ru_dict[rus_word] += f", {eng_part}"
                else:
                    en_ru_dict[rus_word] = eng_part

sorted_items = sorted(en_ru_dict.items())

with open('ru-en.txt', 'w', encoding='utf-8') as file:
    for rus_word, eng_translation in sorted_items:
        file.write(f"{rus_word} – {eng_translation}\n")

print("Русско-английский словарь создан!")
print(f"   Файл: ru-en.txt")
print(f"   Количество записей: {len(sorted_items)}")