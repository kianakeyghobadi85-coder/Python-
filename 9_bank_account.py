class BankAccount:

    def __init__(self, acc_num, name, balance):
        self.acc_num = acc_num
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposit: {amount} | Balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient balance!")

        self.balance -= amount
        print(f"Withdraw: {amount} | Balance: {self.balance}")

    def transfer(self, amount, t_acc):
        self.withdraw(amount)
        t_acc.deposit(amount)
        print("Transfer completed successfully.")


acc1 = BankAccount("123", "Sara", 1000)
acc2 = BankAccount("234", "Ali", 2000)

print(acc1.name)
acc1.transfer(500, acc2)
