def cal(a,b):
    return a+b, a-b

add,sub=cal(10,20)
print(add,sub)

#when we dont know how many args we will have then we will use *args

def sum_of_numbers(*args):
    sum=0
    print(args)
    for i in args:
     sum += i
    return sum 
result=sum_of_numbers(1,2,3,4,5,6,7,8)
print(result)

#**kwargs supose if we want to send multiple named arguments we use **kwargs

def students(name,age,course,place):
    print(name ,place ,age , course)
students("varun",25,"MCA","DVG")
#in above example arguments values should be in proper order if you want to send in diffrent order use named arguments

students(name="Arunan", place="Bang",age=30, course="MBA")

def food_order(**kwargs):
   print("........................................")
   print(kwargs)
   print(kwargs.keys())
   print(kwargs.values())
   
   

food_order(starter="kabab",rice="biriyani",roti="butter-nan",drinks="thumps_up")

#using both *args and **kwargs in same program
def display(*args, **kwargs):
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)

display(10, 20, 30, name="Varun", age=26)