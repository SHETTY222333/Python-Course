# # User defined functions
# # The user functions are classified into following wayts based on parameyters and returns
    # 1. withour parameters and without return
    # 2. without parameters and with return
    # 3. with parameters and without return
    # 4. with parameters and with return

# 4. With parameters and with return

#Prime number or not using functions
# Functoin definition block
def even_or_odd(num:int) -> str:
    if num % 2 == 0:
        return "even"    # --------> return keyword is te termination point for function definition block
        print ("HI")     # ---------------> if return keyword is executed no other down statement after the return will be execute 
    else:
        print("HELLO")
        return "odd"
        
# Functoin calling block
res = even_or_odd(6)
print(res)
print(even_or_odd(11))
print()

# Sum of two numbers
def sum(x:int,y:int):
    return x+y
x=int(input())
y = int(input())
s=sum(x,y)
print(s)
print()
     # OR
x,y= map(int,input().split())
s=sum(x,y)
print(s)
print()

# Division of two numbers using functions
def div(num1:int,num2:int):
    if num2 == 0:
        return "zero Division not possible"
    else:
        return num1/num2
x,y = map(int,input().split())
res = div(x,y)
print(res)
print(type(res))