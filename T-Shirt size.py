# 17. T-Shirt Size
# Below 36 inches = Small, 36–40 inches = Medium, above 40 inches = Large.
# Test Case 1
# Input: Chest: 38
# Output: Medium size
# Test Case 2
# Input: Chest: 42
# Output: Large size

n = int(input())
if n <= 36:
    print("Samll Size")
elif n <= 40:
    print("Medium Size")
else:
    print("Large Size")