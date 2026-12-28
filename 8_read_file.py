attempts = 3

while attempts > 0:

    filename = input("Enter the file name: ")

    try:
        with open(filename, 'r') as f:
            print(f.read())
            break

    except FileNotFoundError:
        print("File not found.")
        attempts -= 1

else:
    print("Access blocked.")
