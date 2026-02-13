def add_numbers(a, b):
    return a + b


def rectangle_area(length, width):
    return length * width


def is_adult(age):
    if age >= 18:
        return True
    else:
        return False


def greet(name):
    return "Hello, " + name


sum_value = add_numbers(5, 3)
area_value = rectangle_area(4, 6)
adult_status = is_adult(20)
greeting_text = greet("Arsen")

print(sum_value)
print(area_value)
print(adult_status)
print(greeting_text)
