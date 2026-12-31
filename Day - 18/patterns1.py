n = int(input())
for i in range(n):
    for j in range(n):
        if i%2==0:
            print("+",end="")
        else:
            print("-",end="")
        print("",end =" ")
    print()
print()

# Hallow Square (or) Border pattern
n = 5
for i in range(n):
    for j in range(n):
        if i==0 or i ==n-1 or j==0 or j==n-1:
            print("+",end="")
        else:
            print("-",end="")
        print("",end =" ")
    print()
print()

#Diagonal Pattern
n = int(input())
for i in range(n):
    for j in range(n):
        if i==j or (i+j) == n-1:
            print("*",end="")
        else:
            print(" ",end="")
        print("",end =" ")
    print()
print()

# upside Right angle Triangle pattern
n = int(input())
for i in range(n):
    for j in range(n):
        if i<=j:
            print("+",end="")
        else:
            print("-",end="")
        print("",end =" ")
    print()
print()

# Down left side Right angle Triangle pattern
n = int(input())
for i in range(n):
    for j in range(n):
        if i>=j:
            print("+",end="")
        else:
            print("-",end="")
        print("",end =" ")
    print()
print()

# Upper left side Right angle Triangle pattern
n = int(input())
for i in range(n):
    for j in range(n):
        if i+j<=n-1:
            print("+",end="")
        else:
            print("-",end="")
        print("",end =" ")
    print()
print()

# lower right side Right angle Triangle pattern
n = 5
for i in range(n):
    for j in range(n):
        if i+j>=n-1:
            print("+",end="")
        else:
            print("-",end="")
        print("",end =" ")
    print()
print()