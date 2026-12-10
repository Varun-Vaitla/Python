"""
What is Single Inheritance?
When one child class inherits from only one parent class, it is called Single Inheritance.

"""

class Father:
    house="father ownes house"

class Son(Father):
    bike="Son has bike"

s1=Son()
print(s1.house)
print(s1.bike)
