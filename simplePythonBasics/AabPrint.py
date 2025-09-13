print("Hello")
print('Hello')
print("Hello " + "world")
print("Hello " * 2)
print('Sam\'s Hello')
print("Sam's Hello")
print("Sam's \"Hello\"")
print('Sam\'s "Hello"')
print("Sams\n's Hello")
print(r"Sams\n's Hello")  # raw string

val = "Hello world"
print(val)
print(val[0])
print(val[-1])
print(val[0:2])
print(val[0:200])  # No error
print(val[0:])
print(val[:6])
print(val[-2:])
print(val[-7])  # starting included
print(val[-3])  # ending included
print(val[-7:-3])

val = "eclipse"  # reassigning is possible, but not modification
print(val)
# val[1] = 'r'  # error, string is immutable
print(val)
print(len(val))
