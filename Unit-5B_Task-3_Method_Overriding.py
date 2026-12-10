# Program to demonstrate Method Overriding

class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    # Overriding the parent class method
    def sound(self):
        print("Dog barks")

# Creating object of child class
d = Dog()

# Calling overridden method
d.sound()
