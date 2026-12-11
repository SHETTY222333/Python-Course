# Type conversions
print("Type Conversions")
print("--------------------------")
print()

print("1. Implicit Type Conversion")
n1 = 10
n2 = 5.25
n3 = n1 + n2
print(n3)
print(type(n1), type(n2), type(n3))

print("__________________________________")
print("__________________________________")
print()

print("2. Explicit Type Conversion")
a, b = 145, 6
c = a / b
print(c)
print(int(c)) #Converting into Integers
print(type(c))
print(int(2.99999999))
print(int(2.9999999999999999999999999)) # after decimal point if digits are more than 16 then the result will be next number


# print(list(num)) - TypeError





