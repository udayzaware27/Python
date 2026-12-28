class car:
    def __init__(self, name, brand, driving_type):
        self.name = name
        self.brand = brand
        self.driving_type = driving_type

car1 = car(name="Range Rover SV", brand="Land Rover", driving_type="automatic")
print(car1.name)
print(car1.brand)
print(car1.driving_type)

car2 = car(name="XUV 700", brand="Mahindra", driving_type="automatic")
print(car2.name)
print(car2.brand)
print(car2.driving_type)

car3 = car(name="Seltos", brand="Kia", driving_type="Manual")
print(car3.name)
print(car3.brand)
print(car3.driving_type)