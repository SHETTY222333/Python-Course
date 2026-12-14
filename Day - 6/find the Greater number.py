#7. Find the Greater Number
#Read two numbers and display the greater one. If they are equal, display Both numbers are equal.
#Test Case 1
#Input: First: 45, Second: 28
#Output: 45 is greater
#Test Case 2
#Input: First: 30, Second: 30
#Output: Both numbers are equal

num1 = int(input("Enter the First Number"))
num2 = int(input("Enter the Second Number"))
if num1 >= num2:
    print(f"{num1} is Greater than {num2}")
elif num1 == num2:
    print("both are Same")
else:
    print(f"{num1} is Less than {num2}")