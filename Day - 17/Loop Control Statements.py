for i in range(1,5):
    if i ==3:
        print("*")
    print(i)
print()
# Using CONTINUE Statement in loops
for i in range(1,5):
    if i ==3:
        continue
    print(i)
print()

for i in range(1,5):
    if i ==3:
        continue
    print(i)
else:
   print("Done")
print()
# Using BREAK Statement in loops
for i in range(1,5):
    if i ==3:
       break
    print(i)
else:
   print("Done")
print()

for i in range(1,5):
    if i ==10:
        break
    print(i)
else:
   print("Done")
