class Dog:
    species = "Canis familiaris"  # class variable

    def __init__(self, name, age):
        self.name = name      # instance variable
        self.age = age        # instance variable

    def info(self):
        return f"{self.name} is {self.age} years old and belongs to {Dog.species}"


dog1 = Dog("Buddy", 3)
dog2 = Dog("Lucy", 5)

print(dog1.info())
print(dog2.info())

# Изменяем class variable
Dog.species = "Domestic Dog"

print(dog1.info())
print(dog2.info())
