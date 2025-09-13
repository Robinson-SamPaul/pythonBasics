a = {
    1: "One",
    2: "Two"
}
print(a)
print(a[1])
# print(a[3])  # error
print(a.get(3))
print(a.get(3, "Three"))  # not found means, default value of 'Three'
a[4] = "Four"
print(a)
print(a.pop(4))  # will return value, and remove key and value
print(a.keys())
print(a.values())
a[4] = "Forty"
print(a)
print(a.items())

b = {
    1: "Ten",
    3: "Three"
}
c = [
    (7, 'Seven'),
    (1, 'Once')
]

a.update(b)
print(a)
a.update(c)
print(a)
