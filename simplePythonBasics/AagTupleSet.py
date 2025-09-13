# Immutable
tup1 = 1, 2, 3
print(tup1)
tup2 = (3, 44, 2)
print(tup2)
print(tup2.__add__(tup1))
print(tup2)

# unordered and can't contain duplicates
set1 = {1, 3, 1, 5, 2, 3, 5, 78, 45, 4, 6, 9}
print(set1)
set1 = {1, 3, 1, 5, 2.4, 3, 5, 78, 45, 4, 6, 9.3}
print(set1)
set1 = {"apple", "banana", "cherry", "bat", "tropic", "stop"}
print(set1)
