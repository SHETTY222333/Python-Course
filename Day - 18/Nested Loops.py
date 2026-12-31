# Print A pair of dice formations
for i in range(1,7):
    for j in range(1,7):
        print(f"{i,j}",end =" ")
    print()
print()

for i in range(6,0,-1):
    for j in range(6,0,-1):
        print(f"{i,j}",end =" ")
    print()