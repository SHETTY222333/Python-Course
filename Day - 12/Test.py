a =[1,2,3]
b = a
b.append(4)
a.extend([5,6])
print(b, a)
print(len(a) + len(b))
print()

a =[10,20,30,20,40]
x=a.index(20)
y=a.count(20)
a.pop(x)
print(y,a)
print()

a =['a','b','c']
a[1]=a[1].upper()
a.append('m')
print(a[1],a[-1])
print()

s = 'banana'
x =s.replace("a", "o",2)
print(x)
print(x.count("o"))
print()

a =[4,7,2,9,1]
a.remove(max(a))
a.append(max(a))
print(a)
print()

a =[4,7,2,9,1]
a.remove(min(a))
a.append(max(a))
print(a)
print()

s="Python"
x =s[::-1]
y = x.capitalize()
print(y)
print()

a=[1,2,3,4,5]
a[1:4]=[20,30]
print(a)
print()

s="python Hello"
print(s.lower().strip().replace(" ", "_"))
print()

a =[10,20,30]
a.clear()
a.append(100)
print(a)
print()

s = "Hello Python World"
a = s.lower().split()
a[1]=a[1].replace("o","0")
print(" ".join(a).title())
print()