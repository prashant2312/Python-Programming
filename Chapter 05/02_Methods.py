myDict={
    "fast": "In a quick manner",
    "harry": "A coder",
    "marks": [1, 2, 3, 4, 5],
    "anotherdict": {'harry': 'player'},
    1: 2
}


print(myDict.keys())  # This will print all the keys in the dictionary
print(type(myDict.keys()))  # This will print all the keys in the dictionary

print(myDict.values())  # This will print all the values in the dictionary

print(myDict.items())  # This will print all the items (key-value pairs) in the dictionary

print(myDict)

updated_dict ={
    "Lavesh":"My friend",
    "harry": "A dancer"
}

myDict.update(updated_dict)  # This will update the dictionary with new key-value pairs
print(myDict)


print(myDict.get("harry2")) #this will return none if the key is not present
print(myDict["harry"]) #this will throw error if the key is not present

