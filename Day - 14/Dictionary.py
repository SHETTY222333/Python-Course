# Dictionary Characteristics
# 1. Ordered Collection

details = {'name':'Akshay', 'age':22, 'course':'python'}
print(details)
print()

#Dictionary key are unique
# if dictionary contains multiple items with same , in this case that key is update with 
#                                          last defined value

details = {'name':'Akshay', 'course':'python', 'age':22, 'course':'java'}
print(details)
print()

#mutable data types can't be used as keys
# details = {'name':'Akshay', 'age':22, [1,2,3]:20, 'course':'python'}
# print(details)

# Access dictionary value through keys
details = {'name':'Akshay', 'course':'python', 'age':25, 'course':'java'}
print(details)
print(details['name'])
print(details['course'])
print(details['age'])
print()
# print(details['loaction']) ------------------> it raises keyError because location does not exist in dictionary

# Checking whether it is mutable
#update dict values, and items assignment
#while updating the dict values, if key is already exists, avlue will update, otherwise
#                       it will add new item to dictionary

details = {'name':'Akshay', 'course':'python', 'age':25, 'course':'java'}
print(details)
details['name'] = '#AKSHAY'
print(details)
details['age'] = 22
details['course'] = 'SQL'
print(details['age'])
print(details['name'])
print(details['course'])
print(details)
print()

# Item assignment
details['loaction'] = 'India'
details['age'] += 1
print(details)