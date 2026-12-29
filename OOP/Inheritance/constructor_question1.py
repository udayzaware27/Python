'''
Calculate Delivery Partner Earnings

A delivery partner earns a base salary and an incentive for each completed delivery.
The provided Employee class stores the base salary. DeliveryPartner extends it with the number of deliveries and the incentive per delivery. Complete the methods so that the child reuses the parent salary method.
Return the total earnings as an integer.
Rules: Total earnings = base salary + deliveries × incentive per delivery. Zero deliveries or zero incentive adds nothing.
Complete the provided boilerplate and return the answer from the given function. Do not read input or print the answer.

Example 1:
Input:
baseSalary = 10000
deliveries = 20
incentivePerDelivery = 50

Output:
11000
Explanation: Twenty deliveries earn 1000 in incentives. Add the base salary to get 11000.
'''

class Employee:
    def __init__(self, baseSalary):
        self.baseSalary = baseSalary

    def getSalary(self):
        return self.baseSalary

class DeliveryPartner(Employee):
    def __init__(self, baseSalary, deliveries, incentivePerDelivery):
        super().__init__(baseSalary)
        self.deliveries = deliveries
        self.incentivePerDelivery = incentivePerDelivery

    def earnings(self):
        incentive = self.deliveries * self.incentivePerDelivery
        return self.getSalary() + incentive


def calculateDeliveryPartnerEarnings(baseSalary: int, deliveries: int, incentivePerDelivery: int) -> int:
    partner = DeliveryPartner(baseSalary, deliveries, incentivePerDelivery)
    return partner.earnings()

result = calculateDeliveryPartnerEarnings(25000,5,20)
print(result)