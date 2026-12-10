"""
What is Hierarchical Inheritance?
When two or more child classes inherit from the same parent class, it is called Hierarchical Inheritance.
"""
class Father:
    def property(self):
        print("Father owns a house")

class Son(Father):
    def son_hobby(self):
        print("Son plays cricket")

class Daughter(Father):
    def daughter_hobby(self):
        print("Daughter plays badminton")


s1 = Son()
d1 = Daughter()

s1.property()
s1.son_hobby()

d1.property()
d1.daughter_hobby()

print(".............................................................")


# class Father:
#     house="Father owns house"

# class Son(Father):
#     bike="Son owns bike"

# class Daughter(Father):
#     makeUp="Daughter owns MakeUp kit"

# s1=Son()
# d1=Daughter()

# print("Son has.................")
# print(s1.house)
# print(s1.bike)
# print("Daughter has.............")
# print(d1.house)
# print(d1.makeUp)