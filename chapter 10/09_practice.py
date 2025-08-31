# Question -01
# class Programmer:
#     company="Microsoft"
#     def __init__(self,name,product):
#         self.name=name
#         self.product=product
#     def getInfo(self):
#         print(f"The name of the programmer is {self.name} and product is {self.product}")

# harry=Programmer("Harry","Skype")
# alka=Programmer("Alka","Teams")
# harry.getInfo()
# alka.getInfo()


#Question -02
# class Calculator:
#     def __init__(self,num):
#         self.number=num
#     def square(self):
#         print(f"The value of squre is {self.number**2}")
#     def squreRoot(self):
#         print(f"The cube of the number is {self.number**0.5}")
#     def cube(self):
#         print(f"The value of cube is {self.number**3}")

# a=Calculator(3)
# a.square()
# a.cube()
# a.squreRoot()


#question -03
# class Sample:
#     a="Harry"


# obj=Sample()
# obj.a="Vicky"

# print(Sample.a)#this is called class attribute
# print(obj.a)


#question -04
# class Calculator:
#     def __init__(self,num):
#         self.number=num
#     def square(self):
#         print(f"The value of squre is {self.number**2}")
#     def squreRoot(self):
#         print(f"The cube of the number is {self.number**0.5}")
#     def cube(self):
#         print(f"The value of cube is {self.number**3}")
#     @staticmethod
#     def greet():
#         print("Welcome to the best calculator in the world")


# a=Calculator(1)
# a.greet()


#question -05
# class Train:
#     def __init__(self,name,fare,seats):
#         self.name=name
#         self.fare=fare
#         self.seats=seats
#     def getStatus(self):
#         print(f"The name of the train is {self.name}")
#         print(f"The seats available in the train is {self.seats}")
#     def getFairInfo(self):
#         print(f"The price of the ticket is {self.fare}")
#     def bookTickets(self):
#         if(self.seats>0):
#             print(f"Your ticket is booked! Your seat number is {self.seats}")
#             self.seats=self.seats-1
#         else:
#             print("Book a tatkaal seat")


# intercity=Train("Intercity express: 1011 ",90,300)
# intercity.getFairInfo()
# intercity.getStatus()
# intercity.bookTickets()
# intercity.getStatus()



#question -06
class Sample:
    def __init__(self,name):
        self.name=name


obj=Sample("Harry")
print(obj.name)
