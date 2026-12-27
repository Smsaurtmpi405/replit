from header import (
    save_products,
    save_clients,
    save_employees,
    save_orders,
    make_orders,
    add_trash,
    show_trash,
    create_account,
    show_account,
print_menu,
)

save_products()
save_clients()
save_employees()
save_orders()

user_choice = input('login or create account: ')

if user_choice == "login":
    # user_number_phone = input('Enter your number: ')
    # print_menu(user_number_phone)
    print_menu(input('Enter your number: '))

elif user_choice == "create":
    # user_number_phone = create_account()
    # print_menu(user_number_phone)
    print_menu(create_account())