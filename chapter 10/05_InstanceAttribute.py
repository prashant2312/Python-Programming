class Employee:
    company="Google"
    salary=100


harry=Employee()
rajni=Employee()

# Creating instance attribute salary for both the objects
# harry.salary=300
# rajni.salary=400

harry.salary=45
print(harry.salary)
print(rajni.salary)



# below line will throw error because the address is not present in the class or in the reference object
print(rajni.address)