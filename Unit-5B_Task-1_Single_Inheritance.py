# Program to demonstrate Single Inheritance

class Person:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("Name:", self.name)

class Student(Person):   # Inheriting Person class
    def __init__(self, name, course):
        super().__init__(name)
        self.course = course

    def show(self):
        print("Course:", self.course)

# Creating object of derived class
s = Student("Bharath", "Python")

s.display()   # Inherited method
s.show()
