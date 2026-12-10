# Program to demonstrate Multiple Inheritance

class Father:
    def show_father(self):
        print("Father's Property")

class Mother:
    def show_mother(self):
        print("Mother's Property")

class Child(Father, Mother):
    def show_child(self):
        print("Child's Property")

c = Child()

c.show_father()
c.show_mother()
c.show_child()
