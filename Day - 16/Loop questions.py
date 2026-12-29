# Find First n square values
n = int(input())
for x in range(n+1):
    print(x**2,end=" ")
print()

# Find first n square root values
n = int(input())
for x in range(n):
    print(x**0.5)
print()

# Separate the even and odd numbers among the list of numbers
nums = list(map(int,input().split()))
even=[]
odd=[]
for x in nums:
    if x % 2==0:
        even.append(x)
    else:
        odd.append(x)
print(even)
print(odd)
print()

#Print the nth table
n = int(input())
for  i in range(1,11):
    a = n * i
    print(n, "x", i, "=", a)
print()

# Find the factors of a number
n = int(input())
res = []
for i in range(1,n+1):
    if n % i==0:
        res.append(i)
print(res)