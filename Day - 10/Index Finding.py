#Sub string index finding

#index(sub_str): it returns the first occurance sub_string index postion if exists,otherwise,VAlueError
#find(sub_str): it returns the first occurance sub_string index postion if exists,otherwise,-1

#index 
s = "The sky is blue and ocean is blue"
print(s.index('e'))
print(s.index('is'))
print(s.index('b'))

print("__________________________________________")

#find
s = "The sky is blue and ocean is blue"
print(s.find('e'))
print(s.find('is'))
print(s.find('z'))

print("______________________________________")

s = "The sky is blue and ocean is blue"
print(s.find('e', 5)) #it start checking from 5th position
print(s.index('is',10))
print(s.find('e', -1)) #it start checking from end of string