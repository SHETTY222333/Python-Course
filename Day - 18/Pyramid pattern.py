# Pyramid Pattern
n = int(input())
for i in range(n):
    for j in range(n-i-1+1):  #---------> For printing spaces
        print(" ",end=" ")
    for k in range(2*i+1):   #--------------> For printing stars
        print("*", end=" ")
    print()

# Reverse Pattern
n = int(input())
for i in range(n-1,-1,-1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(2*i+1):
        print("*", end=" ")
    print()

# Diamond Pattern
n = int(input())
for i in range(n):
    for j in range(n-i-1+1):  #---------> For printing spaces
        print(" ",end=" ")
    for k in range(2*i+1):
        print("*", end=" ")
    print()
for i in range(n-2,-1,-1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(2*i+1):
        print("*", end=" ")
    print()


                           # OR
                           # Pyramid pattern
n = int(input())
for i in range(0,n):
    print((n-i-1)* " "+ "*" *(2*i+1))