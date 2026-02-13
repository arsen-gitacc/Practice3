class Father:
    def skills(self):
        return "Gardening, Driving"

class Mother:
    def skills(self):
        return "Cooking, Painting"

class Child(Father, Mother):
    def skills(self):
        father_skills = Father.skills(self)
        mother_skills = Mother.skills(self)
        return f"{father_skills}, {mother_skills}, Coding"

c = Child()
print(c.skills())
