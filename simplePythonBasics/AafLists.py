nums = [2, 8, 4, 5, 7]
print(nums)
print(sum(nums))  # from builtins module
print(max(nums))
print(min(nums))
print(sorted(nums))  # won't affect original
print(nums)
print(nums.sort())  # won't return anything, 'none', will affect original
names = ["Sam", "Rob", "Paul"]
print(names)
print(max(names))
print(min(names))
print(sorted(names))
print(names.sort())
nums.extend(names)  # it'll return 'none' like null
print(nums)
# print(sorted(nums))  # won't work
# nums.sort()

del nums[-1]
print(nums)
print(nums.index(2))  # gives index of value
print(nums.index(8))
# print(nums.index(100))  # error
nums.insert(0, 3)
print(nums)
nums.insert(0, [5, 6])
print(nums)
nums.remove(3)
print(nums)
nums.pop()
print(nums)

ints = range(1, 10, 3)
print(ints)
print(list(ints))
print(set(ints))
print(tuple(ints))
print(len(ints))
print(ints)
vals = list(ints)
print(vals)
zipList = zip(names, vals)
print(zipList)
print(list(zipList))
print(zipList)
print(list(zipList))  # one time extracted the zip, can't reuse
print(set(zip(names, vals)))  # each time zipping it
print(tuple(zip(names, vals)))
print(dict(zip(names, vals)))
# will create something like dictionary,
# but not exactly, name is 3, but vals is 4,
# so zip will return 3value pairs only.
# zip is basically combine key value pairs as set and return back to what type v r converting,
# like list of tuples, set of tuples, tuple of tuples.

print(nums.count(5))
print(nums.count(6))
