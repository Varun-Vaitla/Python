# class Student:
#     def __init__(self):
#         print("constructor is called")

# s1=Student()
# s2=Student()

class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def display(self):
            print(f"Name of Student: {self.name}")
            print(f"age if student: {self.age}")
        # display()

s1=Student("Varun",25)
s2=Student("Arjun",20)

s1.display()

