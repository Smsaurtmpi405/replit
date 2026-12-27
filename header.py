import random
from arrays import *


def save_clients():
    with open("clients.txt", "w", encoding="utf-8") as file:
        for i in range(10):
            file.write(str(i + 1) + "\n")
            client_name = random.choice(client_first_name)

            file.write(client_name + "\n")
            file.write(random.choice(client_last_name) + "\n")
            file.write(random.choice(client_city) + "\n")
            file.write("+380" + str(random.randint(100000000, 999999999)) + "\n")
            file.write(client_name + ".client" + str(i + 1) + "@gmail.com\n")


def save_products():
    with open("products.txt", "w", encoding="utf-8") as file:
        for i in range(10):
            file.write(str(i + 1) + "\n")
            file.write(random.choice(name_goods) + "\n")
            file.write(random.choice(name_provider) + "\n")
            file.write(random.choice(type_delivery) + "\n")
            file.write(str(random.randint(50, 750)) + "\n")
            file.write("2026-10-" + str(random.randint(1, 28)).zfill(2) + "\n")
            file.write("2026-10-" + str(random.randint(1, 28)).zfill(2) + "\n")
            file.write("2026-10-" + str(random.randint(1, 28)).zfill(2) + "\n")
            file.write(str(random.randint(5, 200)) + "\n")
            file.write(str(random.randint(0, 20)) + "\n")
            file.write(str(random.randint(1, 80)) + "\n")
            file.write(str(random.randint(200, 7500)) + "\n")
            file.write(str(random.randint(200, 9000)) + "\n")


def save_employees():
    with open("employees.txt", "w", encoding="utf-8") as file:
        for i in range(10):
            file.write(str(i + 1) + "\n")
            file.write(random.choice(employee_first_name) + "\n")
            file.write(random.choice(employee_last_name) + "\n")
            file.write(random.choice(employee_position) + "\n")
            file.write(str(random.randint(12000, 50000)) + "\n")
            file.write("+380" + str(random.randint(100000000, 999999999)) + "\n")


def save_orders():
    with open("orders.txt", "w", encoding="utf-8") as file:
        for i in range(10):
            file.write(str(i + 1) + "\n")
            file.write(str(random.choice(customer_id)) + "\n")
            file.write(str(random.choice(employee_order_id)) + "\n")
            file.write("2026-10-" + str(random.randint(1, 31)).zfill(2) + "\n")
            file.write(random.choice(order_status) + "\n")
            file.write(str(random.randint(1000, 30000)) + "\n")


def add_trash(user_phone, mss_goods):
    with open("trash.txt", "a", encoding="utf-8") as file:
        for i in range(0, len(mss_goods), 3):
            file.write(user_phone + "\n")
            file.write(mss_goods[i + 1] + "\n")
            file.write(mss_goods[i + 2] + "\n")


def make_orders(user_phone):
    tmp_index = 0
    tmp_index_2 = 4
    mss_number_phone = []

    with open("clients.txt", "r", encoding="utf-8") as file:
        client = file.readlines()

    for i in client:
        if tmp_index == tmp_index_2:
            mss_number_phone.append(i.strip())
            tmp_index_2 += 6
        tmp_index += 1

    # user_phone = input("Введи номер телефона: ")

    if user_phone not in mss_number_phone:
        print("Такого клиента нет")
        return

    print("Клиент найден")

    with open("products.txt", "r", encoding="utf-8") as file:
        products = file.readlines()

    mss_name_goods = []
    mss_price_goods = []
    mss_goods = []

    index_name_goods = 1
    index_price_goods = 12

    for i in range(len(products)):
        if i == index_name_goods:
            mss_name_goods.append(products[i].strip())
            index_name_goods += 13

        if i == index_price_goods:
            mss_price_goods.append(int(products[i].strip()))
            index_price_goods += 13

    print("Назв.тов | Прайс:")

    for i in range(len(mss_name_goods)):
        print(mss_name_goods[i], "|", mss_price_goods[i])

    while True:
        user_choice = input("Для выхода 0. Введи название товара: ")

        if user_choice == "0":
            break

        if user_choice in mss_name_goods:
            index_product = mss_name_goods.index(user_choice)

            user_choice_count = int(input("Выбери кол-во: "))

            index_product = index_product * 13

            count = int(products[index_product + 8])
            returns = int(products[index_product + 9])
            sold = int(products[index_product + 10])

            ostatok = count - sold + returns

            print("Остаток:", ostatok)

            if user_choice_count > 0 and ostatok >= user_choice_count:

                summa = user_choice_count * mss_price_goods[mss_name_goods.index(user_choice)]

                print("Товар добавлен в корзину")
                print("Остаток:", ostatok - user_choice_count)
                print("Сумма:", summa)

                mss_goods.append(str(mss_name_goods.index(user_choice) + 1))
                mss_goods.append(user_choice)
                mss_goods.append(str(user_choice_count))

                products[index_product + 10] = str(sold + user_choice_count) + "\n"

            else:
                print("Недостаточно товара")

        else:
            print("Такого товара нет")

    if len(mss_goods) > 0:

        with open("products.txt", "w", encoding="utf-8") as file:
            for i in products:
                file.write(i)

        add_trash(user_phone, mss_goods)

        print("Корзина сохранена")
        print(mss_goods)


def show_trash(user_phone):
    with open("trash.txt", "r", encoding="utf-8") as file:
        goods = file.readlines()

    # user_number_phone = input("Введи номер телефона: ")

    print("Корзина:")
    print("Товар:", "   Количество")
    for i in range(0, len(goods), 3):
        if user_phone + "\n" == goods[i]:
            print(goods[i + 1], "   ", goods[i + 2])


def show_account(user_phone):
    with open("clients.txt", "r", encoding="utf-8") as file:
        clients = file.readlines()

    found = False

    for i in range(0, len(clients), 6):

        if user_phone == clients[i + 4].strip():
            print("\nМой аккаунт:")
            print("Имя:", clients[i + 1].strip())
            print("Фамилия:", clients[i + 2].strip())
            print("Город:", clients[i + 3].strip())
            print("Телефон:", clients[i + 4].strip())
            print("Почта:", clients[i + 5].strip())

            found = True

    if found == False:
        print("Аккаунт не найден")


def create_account():
    name = input("Введи имя: ")
    surname = input("Введи фамилию: ")
    city = input("Введи город: ")
    while True:
        phone = input("Введи номер телефона: ") #+380675517896
        if phone.[1-11].isdigit() and len(phone) == 12 and phone[0] == '+':
            while True:
                email = input("Введи почту: ") # @gmail.com/ukr.net/

                with open("clients.txt", "r", encoding="utf-8") as file:
                    clients = file.readlines()

                found = False

                for i in range(0, len(clients), 6):
                    if phone == clients[i + 4].strip():
                        found = True

                if found:
                    print("Такой аккаунт уже существует")

                else:
                    client_id = len(clients) // 6 + 1

                    with open("clients.txt", "a", encoding="utf-8") as file:
                        file.write(str(client_id) + "\n")
                        file.write(name + "\n")
                        file.write(surname + "\n")
                        file.write(city + "\n")
                        file.write(phone + "\n")
                        file.write(email + "\n")

                    print("Аккаунт успешно создан!")
                    break

                return phone


def print_menu(user_number_phone):
    while True:

        user_choice = input(
            "Menu:\n"
            "1 - Заказ продукции.\n"
            "2 - Корзина.\n"
            "3 - Аккаунт.\n"
            "0 - Выход.\n"
        )

        if user_choice == "1":
            make_orders(user_number_phone)

        elif user_choice == "2":
            show_trash(user_number_phone)

        elif user_choice == "3":
            show_account(user_number_phone)

        elif user_choice == "0":
            print("Выход из программы")
            break

        else:
            print("Неверный выбор")