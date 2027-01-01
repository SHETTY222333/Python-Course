# Types of arguments
# 1.Positioinal Arguments
# function definition block
def sub(x,y):
    return x-y
# function calling block
a, b =10,5
print(sub(a,b))
print(sub(b,a))
print()

# 2. keyword Arguments
# function definition block
def sub(x,y):
    return x-y
# function calling block
a, b =10,5
print(sub(x=a,y=b))
print(sub(y=b,x=a))
print()

# 3. Default Arguments
# Sum of two numbers
def sum2(x,y):
    return x+y
x = 5
y = 10
s=sum2(x,5)
print(s)
print()

#4. Varaible length positional arguments
def add(a,b=0,*args):
    print(type(args))
    print(args)
    return a+b+sum(args)
res = add(1,2,3,4,5,6,7)
res1 = add(1,2,3,4)
res2 = add(1)
print(res,res1,res2)
print()

#5. Variable length keyword arguments
# Finding one student marks percentage
def per(*args,**kwargs):
    print(type(args))
    print(args)
    print(type(kwargs))
    print(kwargs)
res = per(89,67,87,name = 'akshay',batch='PFS-72')
print()

def per(*marks,**kwargs):
    # print(type(marks))
    # print(marks)
    # print(type(kwargs))
    # print(kwargs)
    percent = sum(marks)/len(marks)
    kwargs['per']=percent
    return kwargs
res = per(89,67,87,name = 'akshay',batch='PFS-72')
print(res)
print()

def per(a,b=0,*marks,**kwargs):
   
    print(a,b,marks,kwargs)
    # print(type(kwargs))
    # print(kwargs)
   
res = per(89,67,name = 'akshay',batch='PFS-72')
print(res)
print()

def per(a,b=0,*marks,**kwargs):
   
    print(a,b,marks,kwargs)
    # print(type(kwargs))
    # print(kwargs)
   
res = per(89)
print(res)