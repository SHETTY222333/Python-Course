#pen = 2 ----> 2*10 ----> 20
#book = 1 ----> 1*50 ----> 50
#bingo = 1 -----> 1*20 ---->20
#            Total --------> 90rs
#if bill < 100 -------> Apply total bill + delivery charges 
# if bill > 100 -------> free delivery

products ={'apple':50,'pen':10,'book':50,'bingo':20,'thumps':30}
print(products)
p1 = input("Enter the product 1: ").lower()
q1 = int(input("Enter the quantity: "))
a = products[p1]*q1
p2 = input("Enter the product 2: ").lower()
q2 = int(input("Enter the quantity: "))
b = products[p2]*q2
p3 = input("Enter the product 3: ").lower()
q3 = int(input("Enter the quantity: "))
c = products[p3]*q3
total = a+b+c
print(total)
if total > 100:
    print("Free delivery: ", total)
else:
    total += 30
    print("Total with delivery charges: ",total)