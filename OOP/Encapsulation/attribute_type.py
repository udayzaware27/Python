#Public Attribute
class Wallet:
    def __init__(self, balance):
        self.balance = balance

w = Wallet(5000)
print(w.balance)
w = Wallet(10000)
print(w.balance)

#Protected Attribute
class Employee:
    def __init__(self, salary):
        self._salary = salary

e = Employee(5000)
print(e._salary)

#Private Attribute
class Wallet_b:
    def __init__(self, balance):
        self.__balance = balance

w = Wallet_b(5000)
print(w.balance)