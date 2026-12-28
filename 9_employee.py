class Employee:
    """An employee with a base salary and 10% tax."""

    def __init__(self, name, id, base_salary):
        self.name = name
        self.id = id
        self.base_salary = base_salary

    def calculate_gross_salary(self):
        return self.base_salary

    def calculate_net_salary(self):
        return self.calculate_gross_salary() * 0.9

    def display_info(self):
        print(f"Name: {self.name} | ID: {self.id} | Base Salary: {self.base_salary}")
        print(f"Gross Salary: {self.calculate_gross_salary()} | Net Salary: {self.calculate_net_salary()}")


class Developer(Employee):
    """A developer is an employee with a bonus."""

    def __init__(self, name, id, base_salary, bonus):
        super().__init__(name, id, base_salary)
        self.bonus = bonus

    def calculate_gross_salary(self):
        return self.base_salary + self.bonus

    def display_info(self):
        super().display_info()
        print(f"Bonus: {self.bonus}")


dev1 = Developer("Arash", "123", 1000, 20)
dev1.display_info()
