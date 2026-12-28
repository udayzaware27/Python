class car:
    def __init__(self, name, brand, price):
        self.name = name
        self.brand = brand
        self.price = price

    #instead of different print satements write one method
    def show_details(self):
        print(self.name)
        print(self.brand)
        print(self.price)


car1 = car(name="Range Rover SV", brand="Land Rover", price=50000000)
car1.show_details() #instead of print call method

car2 = car(name="XUV 700", brand="Mahindra", price=400000)
car2.show_details()