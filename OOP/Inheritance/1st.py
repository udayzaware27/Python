class DeliveryPartner:
    def start_delivery(self):
        print("Delivery Started!")

    def complete_delivery(self):
        print("Delivery Completed!")

class BikeDelivery(DeliveryPartner):
    def refill_fuel(self):
        print("Fuel refilled")

p1 = BikeDelivery()
p1.refill_fuel()
p1.start_delivery()
p1.complete_delivery()