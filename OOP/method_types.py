class car:
    def __init__(self, name, brand, price):
        self.name = name
        self.brand = brand
        self.price = price

    driving_type = "Automatic"

    #instead of different print satements write one method
    #Instance Method
    def show_details(self):
        print(self.name)
        print(self.brand)
        print(self.price)

    #Class Method
    @classmethod
    def change_type(cls, new_type):
        cls.driving_type = new_type

    #Static Method
    @staticmethod
    def calculate_gst(price):
        return price*18/100

car1 = car(name="Range Rover SV", brand="Land Rover", price=50000000)
car2 = car(name="XUV 700", brand="Mahindra", price=400000)

# car1.show_details()
# car2.show_details()

# print(car2.driving_type)
# car2.change_type("Manual")
# print(car2.driving_type)

print(car1.calculate_gst(50000000))