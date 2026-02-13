class Circle:
    pi = 3.14159

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return Circle.pi * self.radius * self.radius

    @classmethod
    def change_pi(cls, new_pi):
        cls.pi = new_pi

    @staticmethod
    def static_message():
        return "This is a circle class"


c1 = Circle(5)
print(c1.area())
print(Circle.static_message())

Circle.change_pi(3.14)
c2 = Circle(5)
print(c2.area())
