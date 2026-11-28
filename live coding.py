cart_items, cart_prices = [], []

while True:

    print("\n1. Add Product")
    print("2. Remove Product")
    print("3. Show Invoice")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        item_name = input("Product name: ")
        item_price = int(input("Product price: "))

        cart_items.append(item_name)
        cart_prices.append(item_price)

    elif choice == "2":

        remove_name = input("Product to remove: ")

        if remove_name in cart_items:
            idx = cart_items.index(remove_name)

            cart_items.pop(idx)
            cart_prices.pop(idx)

        else:
            print("Product not found!")

    elif choice == "3":

        for i in range(len(cart_items)):
            print(f"{cart_items[i]}: {cart_prices[i]} T")

        subtotal = sum(cart_prices)
        tax = subtotal * 0.09
        total_price = subtotal + tax

        print("Subtotal:", subtotal)
        print("Tax:", tax)
        print("Total:", total_price)

    elif choice == "4":
        break