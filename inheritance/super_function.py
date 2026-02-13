class Parent:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hello from Parent, {self.name}"


class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

    def greet(self):
        parent_message = super().greet()
        return f"{parent_message} and I am {self.age} years old"


p = Parent("Arsen")
c = Child("Arsen", 18)

print(p.greet())
print(c.greet())
