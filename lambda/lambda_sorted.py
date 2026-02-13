numbers = [5, 2, 9, 1, 7]

sorted_numbers = sorted(numbers, key=lambda x: x)

names = ["Arsen", "Bob", "Alex", "David"]

sorted_names = sorted(names, key=lambda name: len(name))

students = [
    {"name": "Arsen", "age": 18},
    {"name": "Bob", "age": 20},
    {"name": "Alex", "age": 17}
]

sorted_by_age = sorted(students, key=lambda student: student["age"])

print(sorted_numbers)
print(sorted_names)
print(sorted_by_age)
