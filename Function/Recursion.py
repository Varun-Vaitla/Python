# def display(n):
#     if n==0:
#         return
#     print(n)
#     display(n-1)

# display(5)

num=int(input("Enter number to check factorial: "))

def fact(num):
    if num==0:
        return 1
    return num * fact(num -1)
result=fact(num)
print(result)
"""
fact(5)
5 * fact(4)
5 * 4 * fact(3)
5 * 4 * 3 * fact(2)
5 * 4 * 3 * 2 * fact(1)
5 * 4 * 3 * 2 * 1 * fact(0)

"""