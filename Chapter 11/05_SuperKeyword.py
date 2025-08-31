class Person:
    country="India"

    def __init__(self):
        print("Initializing person constructor")
    def takeBreak(self):
        print("I am breathing ...")

class Employee(Person):
    company="Honda"
    def getSalary(self):
        print(f"Salary is {self.salary}")
    def __init__(self):
        print("Initializing employee")
        super().__init__()

    def takeBreak(self):
        super().takeBreak()
        print("I am an employee so I luckly breathing..")


    
class Programmer(Employee):
    company="Fiver"
    def getSalary(self):
        print("Got salary for programmer")
    def takeBreak(self):
        super().takeBreak()
        print("I am a programmer so I am breathing++")


p=Person()

e=Employee()
# e.takeBreak()

pr=Programmer()
# pr.takeBreak()