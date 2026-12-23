#Tuple Characteristics
#ordered Collection
t = (1,2,'hi','hello',9.0,1,2)
print(t)
print()

#indexing and slicing
t= (1,2,'hi','hello',9.0,1,2)
print(t[-2])
print(t[3])
print(t[:-4:-1])
print(t[-5:-2:-1]) # It returns empty string
print()

# #immutable
# t= (1,2,'hi','hello',9.0,1,2)
# t[1]=100
# print(t) it will get typeError

#Immutable means, after the operation, it doesn't change already existing elements positions.
#                       as well as doesn't change the length of object
t = (1,2,3,[10,20,30],4,5)
print(t[3])
t[3].append(40)
print(t)
print()

# Empty tuple representation
t1 = ()
t2 = tuple()
print(type(t1),type(t2))
print()

# Single element representation in list and tuple
l1 =[0]
t1=(0)
print(type(l1), type(t1))
print()

l1 =[0]
t1=(0)
t2 = (0, ) #we need to assign "," in tuple to tell the difference between integer and tuple
print(type(l1), type(t1),type(t2))