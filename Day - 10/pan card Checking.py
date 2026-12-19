num = input("Enter your pan number: ").upper()
if len(num) == 10:
    if num[0:5].isalpha() and num[5:9].isdigit() and num[9].isalpha():
        print("Pan card is Valid")
    else:
        print("In Valid Pan details")
else:
    print("In Valid Pan number")