# Question -01
# f= open("Poem.txt")

# t=f.read()
# if "Twincle" in t:
#     print("twincle is present")
# else:
#     print("Twincle is not present")

# f.close()



# Question -02

# def game():
#     return 84

# score = game()

# with open("Highscore.txt") as f:
#     hiscore=f.read()

# if hiscore=='':
#     with open("Highscore.txt","w") as f:
#         f.write(str(score))

# elif int(hiscore)<score :
#     with open("Highscore.txt","w") as f:
#         f.write(str(score))



#Question -03
# for i in range(2,21):
#     with open(f"C:\\Users\\Prashant Joshi\\Documents\\Python Programming\\Chapter 09\\Tables\\Multiplication_table_of_{i}","w") as f:
#         for j in range(1,11):
#             f.write(f"{i} * {j} = {i*j} \n")
    

#Question -04
# with open(f"C:\Users\Prashant Joshi\Documents\Python Programming\Chapter 09\sample.txt","r") as f:
#     content = f.read()

# content=content.replace("donkey","%$%$%$")

# with open(f"C:\Users\Prashant Joshi\Documents\Python Programming\Chapter 09\sample.txt","W") as f:
#     f.write(content)



#Question -05
# words=["donkey","monkey","fool"]
# with open("C:\\Users\\Prashant Joshi\\Documents\\Python Programming\\Chapter 09\\sample.txt","r") as f:
#     content = f.read()
# for i in words:
#     content=content.replace(i,"%$%$%$")

# with open("C:\\Users\\Prashant Joshi\\Documents\\Python Programming\\Chapter 09\\sample.txt","w") as f:
#     f.write(content)



#question -07
# words=["donkey","monkey","fool"]
# i=1
# content=True
# with open("C:\\Users\\Prashant Joshi\\Documents\\Python Programming\\Chapter 09\\log.txt","r") as f:
#     while content:

#         content = f.readline()
#         # print(content)
#         if('python' in content.lower()):
#             print("Yes ",i)
#         i+=1


#question -08
# with open("C:\\Users\\Prashant Joshi\\Documents\\Python Programming\\Poem.txt","r") as f:
#     content=f.read()

# with open("C:\\Users\\Prashant Joshi\\Documents\\Python Programming\\Copy.txt","w") as f:
#     f.write(content)



#question -09
# with open("C:\\Users\\Prashant Joshi\\Documents\\Python Programming\\Highscore.txt","r") as f:
#     content=f.read()

# with open("C:\\Users\\Prashant Joshi\\Documents\\Python Programming\\Copy.txt","r") as f:
#     content2=f.read()


# if content==content2:
#     print("files are identical")
# else:
#     print("files are not identical")


#Question -10
# fileName="Highscore.txt"
# with open(fileName,"w") as f:
    # f.write("")


#qustion -11
import os
oldname="sample.txt"
new_name="rename.txt"

with open(oldname,"r") as f:
    content =f.read()

with open(new_name,"w") as f:
    f.write(content)

os.remove(oldname)
