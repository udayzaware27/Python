'''
print(10+20) #addition
print("Machine" + "Learning") #concatination
print([1,2] + [3,4]) # list concatinaton
'''

class Cart:
    def __init__(self, total):
        self.total = total

    def __add__(self, other):
        return self.total + other.total

c1 = Cart(10)
c2 = Cart(20)
print(c1 + c2)

c3 = Cart("Machine ")
c4 = Cart("Learning")
print(c3 + c4)