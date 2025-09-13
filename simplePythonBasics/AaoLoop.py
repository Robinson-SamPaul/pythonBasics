# Conditional loop
i = 0
while i < 5:
    print(i, end=' ')
    i += 1

# Sequential loop
print()
for i in range(5):
    print(i, end=' ')

print()
lst = [1, "jda", [6]]
for i in lst:
    print(i, end=' ')

print()
i = 0
while i < 5:
    if i == 3:
        break
    print(i, end=' ')
    i += 1

print()
i = 0
while i < 5:
    if i == 3:
        i += 1
        # 'i' will be 3, and continue will skip the loop
        # which means increment also will be skipped,
        # so it'll be 3 forever and run forever
        continue
    print(i, end=' ')
    i += 1

print()
i = 0
while i < 5:
    if i == 3:
        pass
        # pass will skip block, continue will skip loop, also be used with class and function
    else:
        print(i, end=' ')
    i += 1

print()
for num in range(7):
    if num == 6:
        print("Number 6 found!")
        break  # if break is called, else will be ignored
else:
    print("Number 6 not found in the list.")

