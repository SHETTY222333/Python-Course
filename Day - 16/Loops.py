# Print 1 to n Even Numbers and odd Numbers
n1 = 10
n2 = 11
n3 = 12
if n1%2==0:
    print(f"{n1} is even")
else:
    print(f"{n1}is odd")

if n2%2==0:
    print(f"{n2} is even")
else:
    print(f"{n2} is odd")

if n3%2==0:
    print(f"{n3} is even")
else:
    print(f"{n3}is odd")
print()
# we can write this type code for maximum 10 or 20 lines but we want more that's why we are using
#                                               loop concepts
#  OR
print()                                                
for n in range(1,5):
    if n % 2 ==0:
        print(f"{n} is even")
    else:
        print(f"{n} is odd")
print()

# Print 1 to n numbers
n = int(input())
for x in range(1,n+1,1):
    print(x)
print()

# Print 1 to n even numbers
n = int(input())
for x in range(2,n+1,2):
    print(x)
print()

# Print 1 to n odd numbers
n = int(input())
for x in range(1,n+1,2):
    print(x)
print()

# First n Even numbers
n = int(input())
for x in range(n):
    print(2*x)
print()

# First n Odd numbers
n = int(input())
for x in range(n):
    print(2*x+1)
    