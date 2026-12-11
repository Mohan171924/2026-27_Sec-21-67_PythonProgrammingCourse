# Python program to create a class and object, and access attributes/methods
class Student:
    def greet(self):
        print("Hello from", self.name)


student = Student()
student.name = "Yogesh"
student.age = 18
print(student.name, student.age)
student.greet()