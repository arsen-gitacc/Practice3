numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))

greater_than_five = list(filter(lambda x: x > 5, numbers))

names = ["Arsen", "Bob", "Alexander", "Tom"]

long_names = list(filter(lambda name: len(name) > 3, names))

print(even_numbers)
print(odd_numbers)
print(greater_than_five)
print(long_names)
