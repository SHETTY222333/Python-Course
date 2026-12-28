# Set Operations
s1 = {1,2,3,4}
s2 = {3,4,5,6}
print(s1.union(s2))
print(s1.intersection(s2))
print(s1.difference(s2))
print(s1.symmetric_difference(s2))
print()

s1 = {1,2,3,4}
s2 = {3,4,5,6}
s3 = {3,7,8}
print(s1.union(s2,s3))
print(s1.intersection(s2,s3))
print(s1.difference(s2,s3))
print(s1.symmetric_difference(s2)) # if we given s3 here it will get TypeError: set.symmetric_difference() takes exactly one argument (2 given)
print()

s1 = {1,2,3,4}
s2 = {3,4,5,6}
s3 = {3,7,8}
print(s1|s2|s3) #union
print(s1&s2&s3) # intersection
print(s1-s2-s3) #difference
print(s1^s2) # symmetric_difference
print()

s1 = {1,2,3,4}
s2 = {3,4,5,6}
s3 = {3,7,8}
s1.intersection_update(s2,s3)
print(s1,s2,s3)
s1.difference_update(s2)
print(s1)
s1.symmetric_difference_update(s2)
print(s1)
print()

# subset, superset and disjoint set
s1 = {1,2,3}
print(s1.issubset({1,2,3,4,5}))
# print({}.issubset({1,2,3,4,5})) -----> in {} this place it will come AttributeError
print(set().issubset({1,2,3,4,5}))
print(s1.issuperset({1,2,3,4,5}))
print(s1.isdisjoint({1,2,3,4,5}))
print(set().isdisjoint({1,2,3,4,5}))