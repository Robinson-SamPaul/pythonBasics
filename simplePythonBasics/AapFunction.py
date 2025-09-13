def fun1():
    print("Hello")


def fun2():
    return "World"


def fun3(age, name):  # formal arguments
    return str(age - 5) + name


def fun4(age=9, name="Rob"):  # default arguments
    return name + str(age - 5)


def fun5(age, *name):  # default arguments, it takes the value as tuple
    return str(age - 5) + str(name)


print(fun1())
print(fun2())
print(fun3(4, "Sam"))  # actual arguments
# print(fun3("Sam", 4))
print(fun3(name="Sam", age=4))  # keyword arguments
print(fun4())
print(fun4(3, "Sam"))
print(fun4(3))
print(fun5(4, "n af", "jn csj"))
