# lists in python
items = ["Honda", "Nissan", "Surf", "Mazda", "Volkswagon"]
print(items)

# accessing list item using the index
print(items[2])

# slicing in python
# slicing from index 2 to 4, we usually minus 1
print(items[2 : 5])


print(items[2 :])
print(items[: 4])

# append/add a new list item
items.append("BMW")
print(items)

# adding a new list item at a specific index
items.insert(2, "Toyota")
print(items)
