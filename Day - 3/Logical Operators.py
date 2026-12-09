print("Logical Operators") # used to combine multiple conditions and returns boolean value as result
print("--------------------")

a = 34
b = 2

print("a > b and a!=b is ", a > b and a!=b) #Two conditions needed to satisfy
print("a < b or a == b is ", a < b and a == b) #Any one condition needed to satisfy
print("a < b not a == b is ",not(a > b and a != b or a < b)) #"not" is totally reverse the condition
