# order placed customers ids
customer_ids = {1,2,3,4,5,6,7,8,9,10}
orders = {'o1': 1,'o2': 3,'o3':5,'o4':1}
# i want order palced customer ids
# print(orders.values()) it allows the duplicates also
OIDS = set(orders.values())
print(OIDS)
# return the customer ids who didn't placed orders
print(customer_ids - OIDS)