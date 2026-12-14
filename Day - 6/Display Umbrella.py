#4. Should I Take an Umbrella?
#If the chance of rain is greater than 50%, display Take an umbrella; otherwise, display No umbrella needed.
#Test Case 1
#Input: Rain chance: 75
#Output: Take an umbrella
#Test Case 2
#Input: Rain chance: 20
#Output: No umbrella needed

rain_chance = int(input("Enter the chance of rain is ="))
if rain_chance >50:
    print("Take an Umbrella")
else:
    print("No Umbrella needed")