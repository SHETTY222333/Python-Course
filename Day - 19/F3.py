# 3. With parameters and without return
# Sum of two numbers
 
# Function definition block
def add(n1,n2:int):
    n = n1+n2

x,y = 10,5
res = add(x,y)
print(res)
print()

def add(n1,n2:int):
    n = n1+n2
    print("This is from function definition:", n)

x,y = 10,5
add(x,y)
print()

def add(n1,n2:int):
    n = n1+n2
    print("This is from function definition:", n)

x,y = 10,5
res=add(x,y)
print(res)
