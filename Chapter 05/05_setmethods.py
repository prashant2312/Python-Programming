b=set()

# Adding elements to the set
b.add(1)
b.add(2)

# b.add([1,3,4]) we can not add list and dictionary as elements to a set
b.add((1,3,4))

# b.add({"key": "value"})  # Adding a dictionary as an element

print(b)

print(len(b))  # Length of the set

# removla of  a item in set
b.remove(2)  # Removing an element from the set
print(b)


# b.remove(12)  # This will raise a KeyError if the element is not found

print(b.pop())  # This removes and returns an arbitrary element from the set


b.clear()  # This clears the set, removing all elements
print(b)  # This will print an empty set



c={1,2,3,4,5}
d={4,5,6,7,8}
print(c.union(d))  # This will return a new set with elements from both sets
print(c.intersection(d))  # This will return a new set with elements common to both sets