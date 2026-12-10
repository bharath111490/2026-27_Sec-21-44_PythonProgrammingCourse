class Student:
    college = "ABC College"   # Class Variable

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

  
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

    # Class Method
    @classmethod
    def show_college(cls):
        print("College:", cls.college)

    # Static Method
    @staticmethod
    def message():
        print("Welcome to Python Programming")

# Creating object
s = Student("Bharath", 85)

# Calling instance method
s.display()

# Calling class method
Student.show_college()

# Calling static method
Student.message()
