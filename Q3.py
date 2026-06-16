from abc import ABC, abstractmethod

class payment(ABC):
    @abstractmethod
    def pay(self):
        pass

    @abstractmethod
    def receipt(self):
        pass

class Gpay(payment):
    def pay(self):
        print("amount is paid successfully")

    def receipt(self):
        print("receipt is generated successfully")

class creditcard(payment):
    def pay (self):
        print("amount paid successfully")
    
    def receipt(self):
        print("receipt is generated successfully")

user1 = Gpay()
user1.pay()
user1.receipt()

