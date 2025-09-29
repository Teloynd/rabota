import random
import string

print("===ГЕНЕРАТОР ПАРОЛЕЙ===")

dlina = int(input("Длина пароля: "))

print("Какие символы использовать: ")
lower = input("Строчные буквы? (да/нет): ").lower() == 'да'
upper = input("Прописные буквы? (да/нет): ").lower() == "да"
digits = input("Цифры? (да/нет): ").lower == "да"
special = input("Спецсимволы? (да/нет): ").lower == "да"


chars = ""
if lower:
    chars += string.ascii_lowercase
if upper:
    chars += string.ascii_uppercase
if digits:
    chars += string.digits
if special:
    chars += "!@#$%^&*"

if not chars:
    chars = string.ascii_letters + string.digits + "!@#$%^&*"

password = ''.join(random.choice(chars) for i in range(dlina))

print("\nВаш пароль:")
print(password)