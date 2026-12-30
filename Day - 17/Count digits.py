# Count total digits in a number
n = int(input())
a =str(n)
print(len(a))  
                                         #OR
n=int(input())
count=0
while n != 0:
    last_digit = n%10
    n=n//10
    count +=1
print(count)
print(last_digit)

print()

# sum of last_digit
n=int(input())
count=0
last_digit=0
while n != 0:
    last_digit += n%10
    n=n//10
    count +=1
print(count)
print(last_digit)
print()

# Reverse of a number
n=int(input())
rev=0
while n != 0:
    last_digit = n%10
    n=n//10
    rev = rev *10 +last_digit
print(rev)
print(n)