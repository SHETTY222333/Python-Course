#Marks to Grade Conversion

num =int(input("Enter The Marks Obtained ="))
if num >= 80 and num <= 100:
    print("A Grade")
elif num >= 65 and num <= 79:
    print("B Grade")
elif num >= 50 and num <= 64:
    print("C Grade")
elif num >= 36 and num <= 49:
    print("D Grade")
elif num <= 35:
    print("F Grade")
else:
    print("Check The Number it is Invalid")