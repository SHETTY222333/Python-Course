# 14. Age Category
# Below 13 = Child, 13 to 19 = Teenager, and 20 or above = Adult.
# Test Case 1
# Input: Age: 15
# Output: Teenager
# Test Case 2
# Input: Age: 25
# Output: Adult

n = int(input())
if n <= 13:
    print("Child")

elif n > 13 and n < 19:
    print("Teenager")
elif n < 60:
    print("Adult")
else:
    print("Grand parents")