cars = {
    "brand":"toyota",
    "model":"M500",
    "store":"Gulshan"
}

# accessing the value of the keys

x = cars.values()

# accessing the value the key store

y = cars.get("store")

# accessing the keys in the dict

z = cars.keys()

print(x)
print(y)
print(z)
print(type(cars))

# adding key and value

cars.update({"color":"red"})

# changing value

cars["brand"] = "yoyoyo"

# remove dict item 
cars.pop("model")

# printing       

print(cars)

