# 3. Default Arguments
# Sum of two numbers
def sum2(x,y):
    return x+y
x = 5
y = 10
s=sum2(x,5)
print(s)
print()

# Sum of three numbers
def sum3(a,b,c):
    return a+b+c
a,b,c=4,5,6
s=sum3(a,b,c)
print(s)
print()

# Sum of four numbers
def sum4(a,b,c,x):
    return a+b+c+x
a,b,c,x = 77,6,54,7
s=sum4(a,b,c,x)
print(s)
print()

def sum(a,b,c=0,x=0):
    return a+b+c+x
a,b,c,x = 1,2,3,4
print(sum(a,b))
print(sum(a,b,c))
print(sum(a,b,c,x))
print()

def sum(a,b,c=0,d=0):
    return a+b+c+d
w,x,y,z = 1,2,3,4
print(sum(w,x))
print(sum(w,x,c))
print(sum(w,x,y,z))
print()

