# define 1 function that should be work 2,3,4 numbers
def sub(a,b,c=0,d=0):
    return a-b-c-d
a,b,c,d = 8,7,6,5
print(sub(a,b))
print(sub(a,b,c))
print(sub(a,b,c,d))
print()