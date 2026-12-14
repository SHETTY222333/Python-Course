# 13. Weather Condition
# If the temperature is 35°C or above, display Hot weather; otherwise, display Normal weather.
# Test Case 1
# Input: Temperature: 39
# Output: Hot weather
# Test Case 2
# Input: Temperature: 28
# Output: Normal weather

n = int(input())
if n >= 35:
    print("Hot Wheather")
else:
    print("Normal Weather")