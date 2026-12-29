class DeliveryPartner:
    def __init__(self, name, earning):
        self.name = name
        self.earning = earning

    def show_details(self):
        print(self.name)
        print(self.earning)


class BikeDelivery(DeliveryPartner):
    def __init__(self, name, earning, age):
        super().__init__(name, earning) #super() --> to access parent class constructor
        self.age = age

p1 = BikeDelivery("Pavan", 25000, 29)
p1.show_details()

print(p1.age)
print(p1.name)