inventory = {}

while True:
    print("\n1. Add Product")
    print("2. Show Products")
    print("3. Sell Product")
    print("4. Total Inventory Value")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == "1":
        name = input("Product name: ")
        price = float(input("Price: "))
        quantity = int(input("Quantity: "))

        inventory[name] = {
            "price": price,
            "quantity": quantity
        }

    elif choice == "2":
        for name, info in inventory.items():
            print(name, info)

    elif choice == "3":
        name = input("Product name: ")
        if name in inventory:
            q = int(input("Quantity: "))
            if q <= inventory[name]["quantity"]:
                inventory[name]["quantity"] -= q
                print("Sold!")
            else:
                print("Not enough stock!")
        else:
            print("Not found!")

    elif choice == "4":
        total = 0
        for info in inventory.values():
            total += info["price"] * info["quantity"]
        print("Total value:", total)

    elif choice == "5":
        break

    else:
        print("Invalid choice!")
