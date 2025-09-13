class Class1:
    pass


class Class2:
    val = 1


class Class3:
    def method(self):
        print(self)
        print(4)


class Class4:
    a = 1

    def __init__(self, b):
        print("Creating circle with diameter {b}".format(b=b))
        self.b = b


class Class5:
    def method(self):
        return self


class Class6:
    def __init__(self, a, b):
        self.b = b
        self.a = a
        self.c = None

    def constructor2(self, a, b, c):
        self.b = b
        self.a = a
        self.c = c

    def add(self):
        return self.a + self.b


val = Class1()
print(Class1)
print(val)
print(type(val))
print()

val = Class2()
print(Class2)
print(val)
print(type(val))
print(val.val)
val.val = 7
print(val.val)
print()

val = Class3()
print(Class3)
print(val)
print(type(val))
print(Class3.method(val))
print(val.method())  # better way of calling method
print()

val = Class4(8)
print(Class4)
print(val)
print(type(val))
print(val.a)
print(val.b)
print()

val = Class5()
print(val)
print(type(val))
val.a = "Sam"
print(val.a)
print(val.method())
print(val.method().a)
print()

val = Class6(2, 3)
print(val)
print(type(val))
print(val.a)
print(val.b)
print(val.add())
print()
