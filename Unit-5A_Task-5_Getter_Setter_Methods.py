# Program to demonstrate Getter and Setter Methods

class Student:
    def __init__(self):
        self.__marks = 0   # Private attribute

    # Getter Method
    def get_marks(self):
        return self.__marks

    # Setter Method
    def set_marks(self, marks):
        self.__marks = marks

# Creating object
s = Student()

# Setting value using setter
s.set_marks(85)

# Getting value using getter
print("Marks:", s.get_marks())
