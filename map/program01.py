#double numbers in list

nums=[10,20,30,40,50]

def dauble(n):
    return n*2

result=map(dauble,nums)
print(result)#<map object at 0x0000012190579C00>
print(list(result))#[20, 40, 60, 80, 100]
print(nums)#[10, 20, 30, 40, 50]

##using lambda
result1=map(lambda n: n*3,nums)
print(list(result1))#[30, 60, 90, 120, 150]

student_deatils={
    "name":"varun",
    "age":21,
    "course":"MCA",
    "pass":True
}

result2=map(lambda n:n,student_deatils)
print(list(result2))