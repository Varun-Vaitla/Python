"""
What is Multiple Inheritance?
When one child class inherits from two or more parent classes, it is called Multiple Inheritance.

"""

class Father:
    home="father owns house"

class Mother:
    gold="Mother owns gold"

class Son(Father,Mother):
    bike="son owns bike"

s1=Son()

print("Sone has.........")
print(s1.home)
print(s1.gold)
print(s1.bike)