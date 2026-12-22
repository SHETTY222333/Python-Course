# Buillt in functions
# len(): length of list
# min(): min value in list
# max(): max value in list
# sum(): sum of all elements in list

lst = [20,304,34,54,35]
print(len(lst),min(lst),max(lst),sum(lst))
print()

# Find Maximum element in list
l = [1,2,3,4,4,5,6,7]
print(max(l))
print()

# Find second maximum and second minimum element
l = [1,2,3,4,5,6,7,8,9]
print(len(l))
l.sort(reverse=  False)
print(l)
second_max = l[len(l)-2]
second_min = l[1]
print(second_max, second_min)


lst = input()
print(type(lst), lst)

lst = input().split()
print(type(lst), lst)

lst = list(map(int, input().split(",")))
print(type(lst), lst)

