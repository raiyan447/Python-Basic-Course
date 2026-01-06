# list start 
# list are used to store multiple item in a single variable , they are changeable , they are indexed , they are ordered
# uses square bracket


mylist = ["apple","banana","mango","cherry"]
# print list
print(mylist)
# the type of it
print(type(mylist))
# lenght of the list
print(len(mylist))


# accesss list item , change list item

myli1 = ["apple","banana","mango","cherry"]
# accesing list item
print(myli1[2])
# changing list item
myli1[3] = "blackberry"
print(myli1)

# adding list item
myli1.append("nomore")
print(myli1)
print(type(myli1))


# joining two list

list3 = mylist + myli1

print(list3)

# copy list
myli4 = mylist.copy()
print(myli4)

