from header import (
    save_products,
    save_clients,
    save_employees,
    save_orders,
    make_orders,
    add_trash,
    show_trash,
)

#save_products()
#save_clients()
#save_employees()
#save_orders()

# GG WP DA DA

user_choice = input("Menu:\n 1 - Заказ продукции.\n 2 - Корзина.\n 3 - Аккаунт.\n ")

if user_choice == "1":
    make_orders()
elif user_choice == "2":
    show_trash()
elif user_choice == "3":
    pass
