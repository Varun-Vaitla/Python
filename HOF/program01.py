def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    return a/b

def simple_calculater(fun,x,y):
    return fun(x,y)

result=simple_calculater(sub,10,20)
print(result)