class Person:
    country="India"
    def takeBreak(self):
        print("I am breathing ...")

class Employee(Person):
    company="Honda"
    def getSalary(self):
        print(f"Salary is {self.salary}")

    def takeBreak(self):
        print("I am an employee so I luckly breathing..")


    
class Programmer(Employee):
    company="Fiver"
    def getSalary(self):
        print("Got salary for programmer")
    def takeBreak(self):
        print("I am a programmer so I am breathing++")


p=Person()
p.takeBreak()
# print(p.company)#this will throw error

e=Employee()
e.takeBreak()
print(e.company)
print(e.country)

pr=Programmer()
pr.takeBreak()
print(pr.company)
print(pr.country)