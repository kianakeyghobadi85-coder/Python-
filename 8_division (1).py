try:
    a = float(input("Enter the first number: "))
    b = float(input("Enter the second number: "))

    print(f"Division result: {a / b}")

except ValueError:
    print("Error: Please enter a numeric value.")

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
