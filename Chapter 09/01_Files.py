# use open function to read the content of a file
# f=open("c:\\Users\\Prashant Joshi\\Documents\\Python Programming\\Chapter 09\\sample.txt","r")
f=open("c:\\Users\\Prashant Joshi\\Documents\\Python Programming\\Chapter 09\\sample.txt")#by default is read mode

# data=f.read()#one read method at a time
data=f.read(5)#first5 character for the file

print(data)
f.close()