#add numbers with function

# def add(a,b):
#     return a+b
# sum=add(10,20)
# print(sum)

# #with lambda

# add1=lambda a,b : a+b
# sum1=add1(20,40)
# print(sum1)

# num=int(input("Enter number to check odd or even : "))
# if num%2==0:
#    print("even")
# else:
#    print("odd")

# result="even" if num%2==0 else "odd"
# print(result)

#lambda with conditional expressinon

# oddEven=lambda num: "even" if num%2==0 else "odd"
# result=oddEven(num)
# print(result)

# Create a lambda function to find the cube of a number.
# num1=int(input("Enter number to find cube: "))
# cube=lambda num1: num1 ** 3
# result=cube(num1)
# print(result)

# Create a lambda function to find the largest of two numbers.
n1,n2=int(input("Enter num1: ")),int(input("Enter num2: "))
grater=lambda n1,n2: f"{n1} is bigger" if n1>n2 else f"{n2} is bigger"
result=grater(n1,n2)
print(result)
