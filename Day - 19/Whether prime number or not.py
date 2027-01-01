# Prime number
def num(n):
    for i in range(2,n//2+1):
        if n % i ==0:
            return "not prime"
    else:
        return "prime number"
p=num(11)
print(p)