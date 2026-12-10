class BankAccount:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient Balance!")

    def display(self):
        print("\nAccount Holder:", self.name)
        print("Balance: ₹", self.balance)

acc = BankAccount("Bharath", 5000)

acc.display()
acc.deposit(2000)
acc.withdraw(1000)
acc.display()
