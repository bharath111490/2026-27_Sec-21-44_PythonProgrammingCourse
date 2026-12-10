# Program to demonstrate Polymorphism using Method Overriding

class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

# Polymorphism
animals = [Dog(), Cat()]

for a in animals:
    a.sound()
