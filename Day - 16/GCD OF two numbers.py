# GCD of two numbers
n1 = int(input())
n2 = int(input())
res1 = set()
res2 = set()
for i in range(1,n1+1): # -----------> finding n1 factors
    if n1 %i==0:
        res1.add(i)
print(res1)
for i in range(1,n2+1):   # -----------> finding n2 factors
    if n2 % i==0:
        res2.add(i)
print(res2)
common_factors=res1 & res2 
print(common_factors)
print(max(common_factors))