### Set Mthods
# 1.Element adding method
   #add(ele): it adds specified element to the set, if it is not exists,otherwise nothing
   #update(new_set): it adds all nem_sets elements to set
# 2.Element removing methods
   # remove(ele): it removes the specified element from set, if element is exists,otherwise '''keyError'''
   # discard(ele): it removes the specified element from set, if element is exists,otherwise nothing
   # pop(): it removes the random element from set
# Set Operations
  #union(others):it returns the all elements from set and other sets
  #intersection(others): it returns only the common elements between set and other sets
  #difference(others): it returns the set elements which is not exists in other sets
  #symmetric_difference(other): it returns non common elements between set and other set

# 1.Element adding method
s={1,3,4,5,7}
print(s)
s.add(10)
s.add(5)
print(s)
s.update({1,2,3,4,5,6,7,8,9}) #it will update the all given elements but only once
print(s)
print()

# 2.Element removing methods
s={1,2,3,4,5,6,7}
s.remove(5)
# s.remove(10) KeyError
s.remove(7)
print(s)
s.discard(4) 
# s.discard(10) here 10 not exists in set, so discard not raise any error
print(s)
s.pop()
print(s)
s.clear() # it removes all elements from set
print(s)

# Empty set representation
s1 = {}
s2 = set()
print(type(s1))
print(type(s2))
print(s2)