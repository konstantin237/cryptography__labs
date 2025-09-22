# Алфавит (с Ё)
RU_ALPHABET = ["А","Б","В","Г","Д","Е","Ё","Ж","З","И","Й","К","Л","М","Н","О",
               "П","Р","С","Т","У","Ф","Х","Ц","Ч","Ш","Щ","Ъ","Ы","Ь","Э","Ю","Я"]

def caesar_encrypt(text, s):
    """Обычный шифр Цезаря (сдвиг на s позиций, алфавит с Ё)."""
    size = len(RU_ALPHABET)
    pos = {ch: i for i, ch in enumerate(RU_ALPHABET)}
    out = []
    for ch in text:
        if ch.upper() in pos:
            idx = pos[ch.upper()]
            new_idx = (idx + s) % size
            new_ch = RU_ALPHABET[new_idx]
            out.append(new_ch.lower() if ch.islower() else new_ch)
        else:
            out.append(ch)  # пробелы и знаки препинания не меняем
    return ''.join(out)

def caesar_decrypt(text, s):
    """Расшифровка обычного Цезаря."""
    return caesar_encrypt(text, -s)

def progressive_encrypt(text, s, d, count_nonletters=False):
    """Прогрессивный шифр Цезаря (сдвиг_i = s + (i-1)*d)."""
    pos = {ch: i for i, ch in enumerate(RU_ALPHABET)}
    size = len(RU_ALPHABET)
    out = []
    i = 0
    for ch in text:
        if ch.upper() in pos:
            shift_i = s + i * d
            new_idx = (pos[ch.upper()] + shift_i) % size
            new_ch = RU_ALPHABET[new_idx]
            out.append(new_ch.lower() if ch.islower() else new_ch)
            i += 1
        else:
            out.append(ch)
            if count_nonletters:
                i += 1
    return ''.join(out)

def progressive_decrypt(text, s, d, count_nonletters=False):
    """Расшифровка прогрессивного шифра Цезаря."""
    pos = {ch: i for i, ch in enumerate(RU_ALPHABET)}
    size = len(RU_ALPHABET)
    out = []
    i = 0
    for ch in text:
        if ch.upper() in pos:
            shift_i = s + i * d
            new_idx = (pos[ch.upper()] - shift_i) % size
            new_ch = RU_ALPHABET[new_idx]
            out.append(new_ch.lower() if ch.islower() else new_ch)
            i += 1
        else:
            out.append(ch)
            if count_nonletters:
                i += 1
    return ''.join(out)

# === Ввод фразы пользователем ===
phrase = input("Введите фразу для шифрования: ")

# === Примеры работы ===
print("Обычный Цезарь (сдвиг 3):", caesar_encrypt(phrase, 3))
print("Обычный Цезарь (расшифровка, сдвиг 3):", caesar_decrypt(caesar_encrypt(phrase, 3), 3))

print("Прогрессивный Цезарь (s=1, d=1, без учёта пробелов):",
      progressive_encrypt(phrase, 1, 1, count_nonletters=False))
print("Прогрессивный Цезарь (расшифровка):",
      progressive_decrypt(progressive_encrypt(phrase, 1, 1, count_nonletters=False), 1, 1))
