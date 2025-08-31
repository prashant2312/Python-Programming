#question -01
def greatest(a,b,c):
    if a>b:
        if a>c:
            return a
        return c
    else: 
        if b>c:
            return b
        else:
            return c
        

print(greatest(10,20,30))



# Question -02
def far(celcius):
    return celcius*(9/5)+32

print(far(36))



#Question -03
# Prevent new line in print function
print("Hello ",end="")
print("How ",end="")
print("are ",end="")
print("you")


#Question -04
# SumForNNaturalNumber
def SumOfNaturalNumber(n):
    if(n==0):
        return 0
    return n+SumOfNaturalNumber(n-1)


print(SumOfNaturalNumber(6))


#Question -05

n=3
for i in range(n):
    print("*"*(n-i))



#question -07
# string srip: removes extra spaces
# this="   harry is good    "
# print(this)
# print(this.strip())
def remove_and_split(string,word):
    newStr=string.replace(word,"")
    return newStr.strip()

this="   Harry is a good   "
print(remove_and_split(this,"Harry"))

#Quesstion -08
def Multiplication(num):
    table=""
    for i in range(1,11):
        table=table + str(num)+ " * " + str(i)+ " = " +str(num*i)+"\n"
    return table

print(Multiplication(5))