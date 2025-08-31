# Question - 01
# a=int(input("Enter a number: "))
# b=int(input("Enter another number: "))
# c=int(input("Enter one more number: "))
# d=int(input("Enter the last number: "))

# if(a>b and a>c and a>d):
#     print("Greatest number is: ", a)
# elif(b>a and b>c and b>d):
#     print("Greatest number is: ", b)
# elif(c>a and c>b and c>d):
#     print("Greatest number is: ", c)
# elif(d>a and d>b and d>c):
#     print("Greatest number is: ", d)
# else:
#     print("All numbers are equal or invalid input.")

# Question - 02
# sub1=int(input("Enter marks of subject 1: "))
# sub2=int(input("Enter marks of subject 2: "))
# sub3=int(input("Enter marks of subject 3: "))

# if(sub1<33 or sub2<33 or sub3<33):
#     print("You are fail in one or more subjects.")
# elif((sub1+sub2+sub3)/3<40):
#     print("You are fail in overall percentage.")
# else:
#     print("you are pass in all the subjects.")


# Question - 03
# comment=input("Enter your comment: ")
# spam=False
# if("make a lot of money" in comment):
#     spam=True
# elif("buy now" in comment):
#     spam=True
# elif("click this" in comment):
#     spam=True
# elif("subscribe this" in comment):
#     spam=True
# else:
#     print("This is not spam comment.")

# if spam:
#     print("This text is spam.")


# Question - 04
# name=input("Enter your name: ")

# if(len(name)<10):
#     print("Name is less than 10 characters.")
# else:
#     print("Name is fine")



# Question - 05
# a=["ABC", "DEF", "GHI", "JKL", "MNO"]
# name=input("Enter the name to check: ")
# if(name in a):
#     print("Name is present in the list.")
# else:
#     print("Name is not present in the list.")


# Question - 06
# marks=int(input("Enter your marks: "))

# if(marks>=90):
#     print("Your grade is Ex")
# elif(marks>=80 and marks<90):
#     print("Grade is A")
# elif(marks>=70 and marks<80):
#     print("Grade is b")
# elif(marks>=60 and marks<70):
#     print("Grade is c")
# else:
#     print("You failed in the exam.")


# Question - 07
post=input("Enter your post: ")

if("harry" in post.lower()):
    print("This post is about Harry.")
else:
    print("this post is not about Harry.")