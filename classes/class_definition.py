class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return "Hello, " + self.name

    def is_adult(self):
        return self.age >= 18


class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade

    def get_grade(self):
        return self.grade


p = Person("Arsen", 18)
s = Student("Arsen", 18, 11)

print(p.greet())
print(p.is_adult())
print(s.greet())
print(s.get_grade())
