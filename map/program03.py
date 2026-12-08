#We can pass multiple iterables to map().
a=[10,20,30,40]
b=[1,2,3,4]

result=map(lambda x,y:x+y,a,b)
print(list(result))