# 19. Phone Battery
# If battery percentage is 20 or below, display Charge your phone; otherwise, display Battery is sufficient.
# Test Case 1
# Input: Battery: 15
# Output: Charge your phone
# Test Case 2
# Input: Battery: 65
# Output: Battery is sufficient

n = int(input())
if n <= 20:
    print("Charge your Phone")
elif n > 20 and n <= 80:
    print("Battery is Sufficient")
elif n <= 100:
    print("Battery is Full")
else:
    print("Invalid Number")