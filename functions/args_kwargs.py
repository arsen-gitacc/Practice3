def sum_all(*args):
    total = 0
    for number in args:
        total += number
    return total


def print_names(*args):
    result = ""
    for name in args:
        result += name + " "
    return result


def user_info(**kwargs):
    info = ""
    for key, value in kwargs.items():
        info += f"{key}: {value} "
    return info


def multiply_values(multiplier, *args, **kwargs):
    total = 0
    for number in args:
        total += number * multiplier

    extra = 0
    for value in kwargs.values():
        extra += value

    return total + extra


a = sum_all(1, 2, 3, 4)
b = print_names("Arsen", "Alex", "Bob")
c = user_info(name="Arsen", age=18, city="Almaty")
d = multiply_values(2, 1, 2, 3, bonus=5, extra=10)

print(a)
print(b)
print(c)
print(d)
