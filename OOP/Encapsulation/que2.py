''' Manage Prepaid Wallet Balance

You are given the starting balance of a prepaid wallet, an amount to add and an amount to withdraw. Create a class named Wallet and keep its balance private. The constructor sets the starting balance.
Create methods to add money, withdraw money and get the current balance. Add money first, then attempt the withdrawal. Only positive amounts are accepted. A withdrawal must not exceed the available balance. Ignore invalid requests and keep the balance unchanged.
Create a wallet object and return its final balance as an integer using its getter method.
Important: Define the required class independently of the entry function (and entry class, where applicable). Keep its state private. Use the entry function to create an object, call its methods and return the answer. Do not read input manually or print the answer.
C version: C has no classes or private access modifier. Use a named struct and associated functions for initialization, validation and access. The entry function must access the state through these functions, not directly through struct fields. This models encapsulation by convention, not enforced privacy. The input and output remain the same.

Example 

Input:
initialBalance = 100
addAmount = 50
withdrawAmount = 30

Output:
120
'''

class Wallet:

    def __init__(self, initialBalance):
        self.__initialBalance = initialBalance

    def addMoney(self, amount):
        if amount >=0:
            self.__initialBalance += amount

    def withdraw(self, amount):
        if amount >=0 and amount <= self.__initialBalance:
            self.__initialBalance -= amount

    def getBalance(self):
        return self.__initialBalance


def managePrepaidWalletBalance(initialBalance: int, addAmount: int, withdrawAmount: int) -> int:
    balance = Wallet(initialBalance)
    balance.addMoney(addAmount)
    balance.withdraw(withdrawAmount)

    return balance.getBalance()

print(managePrepaidWalletBalance(100, 50, 30))