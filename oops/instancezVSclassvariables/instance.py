"""
1. What are Instance Variables?
Instance variables are variables that belong to an individual object of a class.
- Each object has its own copy of instance variables.
- They are usually declared inside the __init__() constructor using self.
- Changing one object's instance variable does not affect another object's variable.

"""

class Student:
    def __init__(self,name="no name",subject="no subject"):
        self.name=name
        self.subject=subject

    def display(self):
        print(f"student name: {self.name}")
        print(f"student subject: {self.subject}")
s1=Student("Varun","English")
s2=Student("Naveen","Kannada")
s3=Student()

s1.display()
s2.display()
s3.display()

print("____________________________________________")

s1.name="Sandhya"
s1.display()
s2.display()
s3.display()
