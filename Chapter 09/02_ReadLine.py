f=open("c:\\Users\\Prashant Joshi\\Documents\\Python Programming\\Chapter 09\\sample.txt")#by default is read mode

data=f.readline()#read first line

print(data)
data=f.readline()#read second line
print(data)
data=f.readline()#read third line
print(data)
f.close()