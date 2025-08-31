class Employee:
    company="Google"
    def  __init__(self,name,salary,subunit):
        self.name=name
        self.salary=salary
        print("this is constructor")
    def getSalary(self,signature):
        print(f"Salary for this employee working in {self.company} is {self.salary}\n{signature}")
    @staticmethod
    def greet():
        print("Good morning sir")
    @staticmethod
    def time():
        print("this is time method")



harry=Employee("harry",10000,'ABC')
harry.getSalary("Thanks")