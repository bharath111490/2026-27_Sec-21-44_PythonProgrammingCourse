class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age
        print("Constructor called!")

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

s1 = Student("Bharath", 20)

s1.display()
