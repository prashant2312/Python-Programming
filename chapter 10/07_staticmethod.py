class Employee:
    company="Google"
    def getSalary(self,signature):
        print(f"Salary for this employee working in {self.company} is {self.salary}\n{signature}")
    @staticmethod
    def greet():
        print("Good morning sir")
    @staticmethod
    def time():
        print("this is time method")

harry=Employee()
harry.salary=1000
harry.getSalary("thanks")
harry.greet()