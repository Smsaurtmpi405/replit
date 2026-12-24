from header import (
    save_products,
    save_clients,
    save_employees,
    save_orders,
    make_orders,
    add_trash,
    show_trash,
    create_account,
)

save_products()
save_clients()
save_employees()
save_orders()
while True:

    user_choice = input(
        "Menu:\n"
        "1 - Заказ продукции.\n"
        "2 - Корзина.\n"
        "3 - Аккаунт.\n"
        "0 - Выход.\n"
    )

    if user_choice == "1":
        make_orders()

    elif user_choice == "2":
        show_trash()

    elif user_choice == "3":
        create_account()

    elif user_choice == "0":
        print("Выход из программы")
        break

    else:
        print("Неверный выбор")


# создать цикл - чтоб можно было выбирать пункты
# создать аккаунт (номер,фио,заказы)