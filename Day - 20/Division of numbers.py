# define 1 function that should be work 2,3,4 numbers
def mul(a,b,c=1,d=1):
    return a/b or b/c or c/d or d/a
a,b,c,d = 1,2,3,4
print(mul(a,b))
print(mul(a,b,c))
print(mul(a,b,c,d))
print()

l= [1,2,3,4]
l.append(10)
print(l)
l.pop()
print(l)