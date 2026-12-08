# filter method
nums=[1,2,3,4,5,6,7,8,9,10,11,12,13]
names=["varun","arun","naveen","Arjun"]
text="varun"


def check_even(n):
    if n%2==0:
        return n

def grater_10(n):
    return n>10

def namestarts_a(n):
    if n.startswith("a") or n.startswith("A"):
        return n


result=filter(check_even,nums)
print(list(result))

result1=filter(grater_10,nums)
print(tuple(result1))

result2=filter(namestarts_a,names)
print(list(result2))

numbers = [10, 15, 20, 30, 35, 45, 50]

result = filter(lambda n: n % 3 == 0 and n % 5 == 0, numbers)

print(list(result))