num1 = int(input("Enter the 1st Number: "))
num2 = int(input("Enter the 2nd Number: "))
num3 = int(input("Enter the 3rd Number: "))
if num1 <= num2 and num1 <= num3:
    print("Minimum Number is: ", num1)
elif num2 <= num3:
    print("Minimum Number is: ",num2) 
else:
    print("Minimum Number is: ", num3)