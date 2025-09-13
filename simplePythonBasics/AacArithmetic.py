import math

print(1 + 2)
# In interpreter, (_) + 4, this will work, as underscore means previous output
print(1 - 2)
print(5 - 2.5)
print(5.5 - 2)
print(3 * 2)
print(1 / 2)
print(1 // 2)
print(1 % 2)
print(2 ** 2)
print(4 ** 0.5)
print(4 ** (1 / 2))
print(math.floor(4 ** (1 / 2)))
print(math.ceil(4 ** (1 / 2)))
print(math.floor(0.4))
print(math.floor(0.5))
print(math.ceil(0.4))
print(math.ceil(0.5))
print("Round")
print(round(0.4))
print(round(0.50))  # not getting '1'
print(round(0.51))  # getting '1'
print(round(0.50, 0))  # not getting '1'
print(round(0.51, 0))  # getting '1'
print(round(0.6))
print("PI")
print(round(3.1456, 2))
print(round(3.1455, 2))
print(round(3.1451, 2))
print(round(3.1450, 2))
print(round(3.144, 2))


def custom_round(number):
    integer_part = int(number)
    decimal_part = number - integer_part

    if decimal_part < 0.5:
        return integer_part
    else:
        return integer_part + 1


print(custom_round(3.4))  # Output: 3
print(custom_round(3.5))  # Output: 4

first_name = "Bob"
last_name = "Daily"
print(first_name[-3:])
print(first_name[-3:0])

fixed_first_name = "R" + first_name[1:]
print(fixed_first_name)

a = 3
b = 6
print(a, b)
a, b = b, a
print(a, b)

a = 'inf'
print(a)
positive_infinity = float(a)
print(positive_infinity)
print(1e300)
print(1e300 < positive_infinity)


