print("what are the vowels present")
name = input("Enter the Character: ")
vowels = "aeiouAEIOU"
for i in vowels:
    if i in name:
        print("it contains vowels")
    else:
        print("it doesn't contains vowels")