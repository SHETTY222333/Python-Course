print("Swapping two number")
a, b = 10, 20
print("Before swapping :")
print(a, b, id(a), id(b))
print("After swapping :")
a, b = b, a
print("a =",id(a),"b =",id(b))