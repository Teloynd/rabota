def print_pack_report(number):
    for i in range(number, 0, -1):
        if i % 3 == 0 and i % 5 == 0:
            print(f"{i} - расфосцем по 3 или 5")
        elif i % 5 == 0:
            print(f"{i} - расфосуем по 5")
        elif i % 3 == 0:
            print(f"{i} - расфосуем по 3")
        else:
            print(f"{i} - не заказываем")

print_pack_report(50)