#python allowes us to return multipe values
def calculater(a,b):
    addition=a + b
    substraction= a - b
    multiplication= a * b
    division = a / b
    return addition, substraction, multiplication, division

result=calculater(10,20)
print(result)#(30, -10, 200, 0.5)

add,sub,mul,div=calculater(10,20)
print(add)
print(sub)
print(mul)
print(div)
"""
30
-10
200
0.5

"""