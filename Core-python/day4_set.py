collection = {1, 2, 3 ,4}
print(type(collection) )
# collection.add(5)
print(collection)

print(len(collection)) # total number of items
collection.remove(3)
print(collection)


null_set = set()
print(type(null_set))


# collection = {} # empty dictionary
# collection = set () # empty set ; syntax
# print(type(collection))

set1= {1,2,3,4}
set2= {3,4,5,6,}
null_set= set1.union(set2)
print(null_set) # {1, 2, 3, 4, 5, 6}
print(set1.union(set2)) # {1, 2, 3, 4, 5, 6}

dictonary = {
    "cat": "a small animal",
    "table" : "a piece of furniture, list of facts and figures"
    }

print(dictonary)