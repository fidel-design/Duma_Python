# dictionary in python
person = {
    'firstname' : "John",
    'lastname' : "Doe",
    'age' : 20,
    'colors' : ["blue", "green"],
    'salary' : 5000
}
print(person)

# acessing a specific key-value pair using the key
print(person['age'])
print(person['salary'])

# updating the values in key-value pairs
# the keys cannot be change
person['age'] = 34
print(person)

# updating new key-value pairs in the dictionary
person['Passport'] = "B0078hn"
print(person)

# removing a key-value pair from the dictionary
del person['lastname']
print(person)