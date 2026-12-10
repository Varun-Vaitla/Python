"""
4. Class Methods
Definition
Class methods are methods that operate on the class rather than individual objects. They are mainly used to access or modify class variables.

Important points:
- Defined using the @classmethod decorator.
- Take cls as the first parameter.
- cls refers to the current class.
- Can access and modify class variables.
- Can be called using the class name or object name.

Explanation:
- @classmethod is a decorator.
- change_college() is a class method.
- cls refers to the Student class.
- cls.college modifies the class variable.
- Both objects access the updated college name.

"""
class Student:
    college="PESITM"
    @classmethod
    def change_college(cls,name):
        cls.college=name

s1=Student()
s2=Student()
print(s1.college)
print(Student.college)
print(s2.college)
print(Student.college)

print(".......................")

s1.change_college("VTU")

s1=Student()
s2=Student()
print(s1.college)
print(Student.college)
print(s2.college)
print(Student.college)
