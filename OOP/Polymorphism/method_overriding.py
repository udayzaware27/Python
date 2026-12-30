class Employee:
    def calculate_s(self):
        return 30000

class Manager:
    def calculate_s(self):
        return 50000 + 10000

emp = Employee()
mana = Manager()

print(emp.calculate_s())
print(mana.calculate_s())