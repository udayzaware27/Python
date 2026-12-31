class Employee:
    def __init__(self, salary):
        self.__salary = salary #Private Attribute

    def get_salary(self):
        return self.__salary

    def set_salary(self, new_salary):
        if new_salary >= 0:
            self.__salary = new_salary
        else:
            print("Invalid Salary!")

emp = Employee(50000)
print(emp.get_salary())

emp.set_salary(60000)
print(emp.get_salary())

emp.set_salary(-60000)
print(emp.get_salary())