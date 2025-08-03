from cart import add_to_cart, remove_from_cart, cart_view

while True:
    choice = int(input('''
Please select an operation:
1) Add product to cart
2) Remove product from cart
3) Take a look at your cart
4) Exit
Enter your choice: '''))

    if choice == 1:
        name = input("Please enter a product name: ")
        add_to_cart(name)
    elif choice == 2:
        name = input("Please enter a product name: ")
        remove_from_cart(name)
    elif choice == 3:
        cart_view()
    elif choice == 4:
        print("Thank you for shopping!")
        break
    else:
        print("Invalid choice. Please select a valid option.")
