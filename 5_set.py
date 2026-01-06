# sets have the same purpose as lists and tuples
# unindexed , unordered , unchangeable
# uses curly braces
mySet = {"apple","mango","banana","malta"}
mySet1 = {1,2,3,4,5,6,7}
      
# seeing its type
print(type(mySet))


# accessing set items (returns bool data )
print("banana" in mySet)

# add set items
mySet.add("pomegranate")
print(mySet)

# remove set items

mySet.remove("pomegranate")
print(mySet)

# joining two sets
mySet2 = mySet | mySet1
print(mySet2)