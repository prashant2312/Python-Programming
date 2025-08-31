# question 01

a=int(input("Enter a number whose table you want: "))
for i in range(1,11):
    # print(str(a)+" * "+str(i)+" = ",i*a)
    print(f"{a} * {i} = {i+a}") #f-string


# question 02
l1=["Harry","Sohan","Sachin","Rahul"]

for name in l1:
    if name.startswith("S"):
        print("Hello ", name)


# question 03

i=1
while i<=10:
    print(f"{a} *{i} = {a*i}")
    i=i+1


# question 04
num = int(input("Enter a number: "))
prime=True
for i in range(2,num):
    if(num % i) == 0:
        prime=False
        break

if prime:
    print("This number is prime")
else:
    print("This number is not prime")



# question 05
n=int(input("Enter a number: "))
i=1
num=0
while i<=n:
    num=num+i
    i=i+1

print(num)



# question 06
n=int(input("Enter the number whose factorial you want to print: "))
fact=1
for i in range(1,n+1):
    fact=fact*i
print(fact)



#question -08
for i in range(1,5):
    print("*"*(i))


#question -07
for i in range(1,4):
    for j in range(1,8):
        if j>=4-i and j<=2+i:
            print("*",end="")
        else:
            print(" ",end="")

        
#question -10
a=int(input("Enter a number whose table you want: "))
for i in range(10,0,-1):
    # print(str(a)+" * "+str(i)+" = ",i*a)
    print(f"{a} * {i} = {i*a}") #f-string


