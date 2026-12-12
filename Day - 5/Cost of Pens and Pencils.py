Amount = int(input())
pen_cost = 7
pencil_cost = 2
no_pens = Amount // pen_cost
print("total pens can be bought = ", no_pens)
remaining_amount = Amount % pen_cost
print("after purchase remaining cost = ", remaining_amount)
no_pencils = remaining_amount // pencil_cost
print("total pens can be bought with remaining amount = ", no_pencils)
remaining_balance = remaining_amount % pencil_cost
print("Remaining balance = ", remaining_balance)

