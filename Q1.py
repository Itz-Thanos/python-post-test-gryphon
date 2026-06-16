class BankAccount:
    def __init__(self):
        self.__balance = 10000

    def deposit(self, amount):
        self.__balance += amount
        print("After deposit balance is:", self.__balance)

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            print("After withdrawal balance is:", self.__balance)
    
    def get_balance(self):
        return self.__balance

customer = BankAccount()
customer.deposit(5000)
customer.withdraw(2000)
print("Final balance is:", customer.get_balance())

    