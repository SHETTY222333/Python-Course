# "separator".join(list_of_words): it joins the all list of words with separator

words = ['THE', 'sky', 'is', 'blue', 'and', 'ocean', 'is', 'blue']
print("".join(words))
print(" ".join(words))
print("-".join(words))
print("\n".join(words))
print()

name = "Dhoni, Virat, Akshay, Rohit, Hardhik, Bhuvi"
#name = ['Dhoni', 'Virat', 'Akshay', 'Rohit', 'Hardhik', 'Bhuvi']
names = name.split(',')
print(names, "\n".join(names))
print()

all_names = "Dhoni, Virat, Akshay, Rohit, Hardhik, Bhuvi"
print(all_names.replace(',', "\n"))
names = all_names.split(',')
print("\n".join(names))