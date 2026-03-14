fruits = ["яблоко", "банан", "апельсин"]
sell = []
while True:
    print("                              МЕНЮ")
    print("1 - Показать товары, 2 - Новые товары, 3 - Продажа товаров, Все что продали за день, История продаж")
    print("                             5 - ВЫЙТИ")
    item = input("\nВыберите действие (1-5): ")

    if item == "1":
        print("Список:",fruits)

    elif item == "2":
        new_item = input("Что добавить? ").lower()
        fruits.append(new_item)
        print("Новый товар:",new_item)
        print("Список:",fruits)

    elif item == "3":
        sell_fruits = input("Введите что продали: ").lower()
        if sell_fruits in fruits:
            fruits.remove(sell_fruits)
            sell.append(sell_fruits)
            print("Продано: ", sell)
            print("Список", fruits)
        else:
            print("Нет такого")

    elif item == "5":
        print("готово")
        break
    else:
        print("НЕТ ТАКОГО")
