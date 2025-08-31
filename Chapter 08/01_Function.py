def percentage(marks):
    return ((marks[0]+marks[1]+marks[2]+marks[3])/400)*100

marks=[45,78,86,77]
percentage1=(percentage(marks))


marks2=[78,45,67,98]
percentage2=percentage(marks2)

print(percentage1)
print(percentage2)




# Quick quiz

def greet(name):
    print("Good day,",name)

def sum(a,b):
    return a+b

greet("harry")

print(sum(10,12))



# Default parameter
def SayHello(name="Harry"):
    print("Say hello to ",name)

SayHello()