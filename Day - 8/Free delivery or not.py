#5. Free Delivery
#An online store gives free delivery for orders of ₹500 or more. Display whether delivery is free or charged.
#Test Case 1
#Input: Order amount: 650
#Output: Free delivery
#Test Case 2
#Input: Order amount: 320
#Output: Delivery charges apply

Delivery_amount =(int(input("Enter the amount ")))
if Delivery_amount >= 500:
    print("Free Delivery")
else:
    print("Delivery Charges Apply")