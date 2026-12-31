class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
        else:
            print("Deposit must be positive!")
    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be positive!")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
    def show_balance(self):
        print("Balance:", self.balance)
acc = BankAccount(1000)
acc.deposit(500)
acc.withdraw(2000)    
acc.withdraw(300)
acc.show_balance()    

