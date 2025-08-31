l1=[1,8,7,2,2,21,15]
print(l1)
# l1.sort()  # This sorts the list in place and returns None
print(l1)  # This will print None because sort() modifies the list in place


# l1.reverse()  # This reverses the list in place and returns None
print(l1)  

l1.append(45) # This adds 45 to the end of the list
l1.append(87)

l1.insert(2,1000)
print(l1)

l1.pop(3)  # This removes the last element from the list and returns it
print(l1)

l1.remove(1000)  # This removes the first occurrence of 1000 from the list
print(l1)