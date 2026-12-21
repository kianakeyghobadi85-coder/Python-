def calculate_overtime(hours, rate=150000):
    return hours * rate * 1.4

def calculate_insurance(salary):
    return salary * 0.07

def calculate_tax(income):
    if income <= 10000000:
        return 0
    elif income <= 20000000:
        return (income - 10000000) * 0.10
    else:
        return 1000000 + (income - 20000000) * 0.15

def calculate_net_salary(salary, housing, grocery, hours):
    overtime = calculate_overtime(hours)
    gross = salary + housing + grocery + overtime

    insurance = calculate_insurance(salary)
    tax = calculate_tax(salary + housing + grocery)

    net = gross - insurance - tax

    return net

print(calculate_net_salary(15000000, 2000000, 1000000, 10))
