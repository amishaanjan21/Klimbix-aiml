class Student:
    def __init__(self, name, year):
        self.name = name
        self.year = year
        self.skills = []

    def learn(self, skill):
        self.skills.append(skill)

students = [Student("Riya", 1), Student("Aman", 2), Student("Sneha", 1)]

students[0].learn("Python")
students[1].learn("Git")
students[2].learn("Java")

for s in students:
    print(s.name, "->", s.skills)
