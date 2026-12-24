### Dictionary methods

# 1. Accessing values :- 
   # '''get(key, default = None)''': It returns the values, if key exisys otherwise, it returns default value
# 2. get keys, values and items
   #keys(): it returns the list of dictionary values
   #values(): it returns the list of dictionary values
   #items(): it returns the list of tuple key-value pairsdetails = {'name':'Akshay', 'course':'python', 'age':22, 'course':'java'}

details = {'name':'Akshay', 'course':'python', 'age':22}
print(details.get('name'))
print(details.get('course','java')) # here python is already assigned to course. so it returns python
print(details.get('course1','java'))
print(details.get('location'))
print(details.get('loaction','India'))
print(details)
print()

#keys()
details = {'name':'Akshay','age':22 ,'course':'python'}
print(details.keys())

#values()
print(details.values())

#items()
print(details.items())
print()

# In Dictionary references can be shared or added to main given dictionary
details = {'name':'Akshay', 'course':'python', 'age':22} # ----------------> Main given Dictionary
print(details)
keys = details.keys()
values = details.values()
items = details.items()
details['location'] = 'India'
details['course1'] = 'java'
print(values)
print(keys)
print(items)
print(details)
print()

# Items adding method
# update(new_dict): The old_dict items update with new_dict items
details = {'name':'Akshay', 'course':'python', 'age':22}
details.update({'location':'India','course':'HTML','course1':'Java'})
print(details)
print()

# items removing method
 # 1. pop(key): it returns the value and remove the specified key items
 # 2. popitem(): it returns and remove last itme
 # 3. clear(): it removes the all items from dictionary

details = {'name':'Akshay', 'course':'python', 'age':22,'course1':'Java'}
details.pop('course1')
print(details)
details.popitem()
print(details)
details.clear()
print(details)
print()

details = {'name':'Akshay', 'course':'python', 'age':22}
details.pop('name')
print(details)
details.popitem()
print(details.popitem())
details.clear()
print(details)