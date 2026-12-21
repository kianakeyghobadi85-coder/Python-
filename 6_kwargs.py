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

def calculate_net_salary(salary, housing, grocery, hours, **kwargs):
    gross = salary + housing + grocery + calculate_overtime(hours)

    deductions = calculate_insurance(salary) + calculate_tax(salary + housing + grocery)

    net = gross - deductions

    if kwargs.get("is_married", False):
        net += 500000

    net += kwargs.get("children", 0) * 200000

    return net


print(calculate_net_salary(15000000, 2000000, 1000000, 10,
                           is_married=True, children=2))
