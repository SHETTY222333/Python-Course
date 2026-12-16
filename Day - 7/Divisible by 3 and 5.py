num = int(input())
if num % 3 == 0 and num % 5 == 0:
    print("FIZZ-BUZZ")
elif num % 5 == 0:
    print("BUZZ")
elif num % 3 == 0:
    print("FIZZ")
else:
    print(f"{num}")