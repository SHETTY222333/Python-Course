# 20. Food Delivery Status
# If delivery time is 30 minutes or less, display On-time delivery; otherwise, display Delayed delivery.
# Test Case 1
# Input: Time: 25 minutes
# Output: On-time delivery
# Test Case 2
# Input: Time: 45 minutes
# Output: Delayed delivery

n = int(input())
if n <= 30:
    print("On-Time Delivery")
else:
    print("Dealyed Delivery")