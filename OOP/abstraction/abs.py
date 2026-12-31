from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass

class UPI(Payment):
    def pay(self):
        print("Payment Through UPI...")

class Card(Payment):
    def pay(self):
        print("Payment Through Card...")

class Wallet(Payment):
    def pay(self):
        print("Payment Through Wallet...")

p1 = UPI()
p2 = Card()
p3 = Wallet()

p1.pay()
p2.pay()
p3.pay()