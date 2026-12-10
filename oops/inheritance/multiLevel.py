"""
What is Multilevel Inheritance?
When a class inherits from another class, and another class inherits from that child class, it is called Multilevel Inheritance.
"""


class Grandfather:
    land="grand father ownes land"

class Father(Grandfather):
    home="father ownes home"

class Son(Father):
    bike="son ownes bike"

g1=Grandfather()
print("Grandfather has.............")
print(g1.land)


f1=Father()
print("Father has.................")
print(f1.land)
print(f1.home)


s1=Son()
print("Son has....................")
print(s1.land)
print(s1.home)
print(s1.bike)