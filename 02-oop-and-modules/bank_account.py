class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited ₹{amount}")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance")
        elif amount <= 0:
            print("Invalid amount")
        else:
            self.balance -= amount
            print(f"Withdrawn ₹{amount}")

    def show_balance(self):
        print(f"Current Balance: ₹{self.balance}")

# Example
acc = BankAccount("Vasu", 1000)
acc.deposit(500)
acc.withdraw(300)
acc.show_balance()