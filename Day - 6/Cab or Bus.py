# 11. Cab or Bus
# If a person's travel budget is ₹150 or more, suggest a cab; otherwise, suggest a bus.
# Test Case 1
# Input: Budget: 250
# Output: Travel by cab
# Test Case 2
# Input: Budget: 60
# Output: Travel by bus

num = int(input("Enter your Budget "))
if num >= 150:
    print("Travel By Cab")
else:
    print("Trave By Bus")