#Reading list of integers from user

lst = input()
print(type(lst), lst)

lst = input().split()
print(type(lst), lst)

lst = list(map(int, input().split(",")))
print(type(lst), lst)