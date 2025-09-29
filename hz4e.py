def caesar_cipher(text, shift, language):
    """
    Шифрует или дешифрует текст
    """

    result = ""
    if language == "ru":
        alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
        alphabet_upper = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
    else:
        alphabet = "abcdefghijklmnopqrstuvwxyz"
        alphabet_upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    for char in text:
        if char in alphabet:
            index = alphabet.index(char)
            new_index = (index + shift) % len(alphabet)
            result += alphabet[new_index]
        elif char in alphabet_upper:
            index = alphabet_upper.index(char)
            new_index = (index + shift) % len(alphabet_upper)
            result += alphabet_upper[new_index]
        else:
            result += char

    return result


def naiti_language(text):
    "Автоматически определяет язык"

    russian_cnt = 0
    english_cnt = 0

    for char in text.lower():
        if 'а' <= char <= 'я' or char == 'ё':
            russian_cnt += 1
        elif 'a' <= char <= 'z':
            english_cnt += 1
    
    if russian_cnt > english_cnt:
        return 'ru'
    else:
        return 'en'
    

print("---ШИФР ЦЕЗАРЯ---")

while True:
    print("\nВыберите действие: ")
    print("1 - зашифровать текст")
    print("2 - Расшифровать текст")
    print("3 - Выйти")

    choice = input("1, 2, 3: ")

    if choice == "3":
        print("Выход")
        break

    if choice in ['1', '2']:
        text = input("Ввести текст:")
        shift = int(input("Сдвиг: "))

        language = naiti_language(text)
        print(f"Найден знак: {'русский' if language == 'ru' else 'английский'}")

    if choice == "1":
        shifr = caesar_cipher(text, shift, language)
        print(f"зафишрованный текст: {shifr}")
    else:
        neshifr = caesar_cipher(text, -shift, language)
        print(f"не зашифрованный текст: {neshifr}")