class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
s1 = Student("Bharath", 20)
print("Student Name:", s1.name)
print("Student Age:", s1.age)
s1.display()
