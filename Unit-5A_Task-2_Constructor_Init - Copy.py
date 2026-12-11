# Python program to demonstrate constructor (__init__ method) in a class
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(self.name, self.age)


s1 = Student("Yogesh", 18)
s1.display()