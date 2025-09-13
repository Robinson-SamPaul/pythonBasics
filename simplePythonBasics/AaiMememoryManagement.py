a = 10
print(a)
print(id(10))

b = a
print(b)
print(id(b))

c = 10
print(c)
print(id(c))

print(id(10))

PI = (3.14,)
# PI[0] = 3.15  # Python don't support constants, so I'm doing this

lst = [1, 2, 3]
print(lst)
print(id(lst))
lst[0] = 9
print(lst)
print(id(lst))  # It's same
