# f=open("another.txt","w")#this will write to to the file. It will create new file if not exist
f=open("another.txt","a")#this will append to the end of the file

f.write("Please write to this file")
f.close()