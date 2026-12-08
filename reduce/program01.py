#reduce

# sum of numbers using normal function

nums=[1,2,3,4,5,6,7,8,9,10]
sum=0
for i in nums:
    sum += i
print(sum)

#sum of all numbers using reduse
from functools import reduce
result=reduce(lambda a,b: a+b,nums)
print(result)

#find max number
max=reduce(lambda a,b: a if a>b else  b,nums)
print(max)

#min
min=reduce(lambda a,b: b if a>b else a,nums)
print(min)