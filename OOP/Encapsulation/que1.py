''' Secure Mobile PIN

You are given a mobile lock PIN and a PIN entered by a user. Both are strings of exactly four digits, so a PIN such as "0123" keeps its leading zero.
Create a MobileLock class with a private PIN field. Initialize it in the constructor and create a method to check whether an entered PIN exactly matches the stored PIN. Do not expose the stored PIN through a getter.
Create a lock object and return a Boolean: true for a match, false otherwise. This is a practice model, not a production authentication system.
Important: Define the required class independently of the entry function (and entry class, where applicable). Keep its state private. Use the entry function to create an object, call its methods and return the answer. Do not read input manually or print the answer.
C version: C has no classes or private access modifier. Use a named struct and associated functions for initialization, validation and access. The entry function must access the state through these functions, not directly through struct fields. This models encapsulation by convention, not enforced privacy. Do not provide a getter for the PIN. The input and output remain the same.

Example 

Input:
storedPin = "1234"
enteredPin = "1234"

Output:
true
'''

class MobileLock:

    def __init__(self, storedPin):
        self.__storedPin = storedPin

    def checkPin(self, attempt):
        return attempt == self.__storedPin

def secureMobilePin(storedPin: str, enteredPin: str) -> bool:
    pin = MobileLock(storedPin)
    return pin.checkPin(enteredPin)
 
print(secureMobilePin('1234', '1234'))
print(secureMobilePin('1234', '5896'))