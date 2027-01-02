def counter(a):
    a+=1
    return a
a=10
res=counter(a)
print(a)
print(res)
print()

# Pass by value : immutable datatypes behaves as pass by value
def counter(a):
    print("Before operation:",id(a))
    a+=1
    print(type(a))
    print("After operation:",id(a))
x=10
print("Outside function:",id(x))
counter(x)
print()

# Pass by reference: mutable datatypes behaves as pass by reference
def counter(a):
    print("Before operation:",id(a))
    a.append(100)
    print("After operation:",id(a))
    # print(a)
x=[1,2,3]
print("Outside function:",id(x))
counter(x)
print("outside after function execution:",id(x))
print(x)
print()   

# Pass by value : immutable datatypes behaves as pass by value
def counter(a):
    print("Before operation:",id(a))
    a+=1
    print(type(a))
    print("After operation:",id(a))
    return a
x=10
print("Outside function:",id(x))
res = counter(x)
print("Outside after function execution:",id(x))
print(x)
print(res)