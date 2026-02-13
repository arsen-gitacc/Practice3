numbers = [1, 2, 3, 4, 5]

squared_numbers = list(map(lambda x: x * x, numbers))

doubled_numbers = list(map(lambda x: x * 2, numbers))

names = ["arsen", "alex", "bob"]

capital_names = list(map(lambda name: name.capitalize(), names))

lengths = list(map(lambda name: len(name), names))

print(squared_numbers)
print(doubled_numbers)
print(capital_names)
print(lengths)
