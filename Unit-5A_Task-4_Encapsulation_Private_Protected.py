# Program to demonstrate Encapsulation using Protected and Private Attributes

class Student:
    def __init__(self, name, marks):
        self._name = name      # Protected attribute
        self.__marks = marks   # Private attribute

    def display(self):
        print("Name:", self._name)
        print("Marks:", self.__marks)

class Result(Student):
    def show(self):
        print("Protected Attribute:", self._name)  # Accessible

# Creating object
s = Result("Bharath", 85)

s.display()
s.show()
