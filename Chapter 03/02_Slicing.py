greeting="Good Morning"
name="harry"
c=greeting+" "+ name #concatenation
print(c)
print(type(name))  # This will print the type of the variable 'name'
print(name[1])
# name[3]='a' this is not allowed

print(name[0:3]) #This is called slicing
print(name[:4])#same as name[0:4]
print(name[1:])  # This will print from index 1 to the end


a=name[1:4:3] #skip 3rd index
print(a)
