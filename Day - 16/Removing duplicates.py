# Remove duplicates with changing order
n =list(map(int,input().split()))
a =set(n)
b = list(a)
print(a)
print(b)
print()
                                                 # OR    
lst =list(map(int,input().split()))
res =list(set(lst))
print(res)
print()

# Remove duplicates without changing order
lst = list(map(int,input().split()))
res =[]
for x in lst:
    if x not in res:
        res.append(x)
print(res)