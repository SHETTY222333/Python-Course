n=int(input())
rev=0
temp = n
while n != 0:
    last_digit = n%10
    n=n//10
    rev = rev *10 +last_digit
print(rev)
if temp == rev:
    print("Palindrome")
else:
    print("Not Palindrome")