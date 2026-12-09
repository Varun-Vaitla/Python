
"""
1. What are Class Variables?
Class variables are variables that belong to the class rather than individual objects.
- They are declared inside the class but outside methods.
- They are shared among all objects of that class.
- They are generally accessed using the class name.

"""
class Student:
    school_name="JAIN PUBLIC SCHOOL"

    def __init__(self,name,age,subject):
        self.name=name
        self.age=age
        self.subject=subject

    def display(self):
        print(f"School Name:{self.school_name}")
        print(f"Student name:{self.name}")
        print(f"student age: {self.age}")
        print(f"student subject:{self.subject}")

s1=Student("VArun",16,"English")
s2=Student("Sandhya",18,"Math")

s1.display()
s2.display()

print(".............................................")

Student.school_name="PESITM"
s1.name="Tarun"
s2.school_name="GMIT"
s1.display()
s2.display()

