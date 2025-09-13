val = "Hello world"

print(val.upper())
print(val.lower())
print(val.title())
print(val.split())
print(val.split('o'))
arrayOfStrs = ["Black", "reapers", "with", "the", "sound", "of", "steel", "on", "stones"]
print(' '.join(arrayOfStrs))
print((" " + val + " ").strip())
print(val.replace("Hello", "Hi"))
print(val.find('z'))
print(val.find('d'))
print(val.find('l'))  # return first index
print("val = {}".format(val))
print("val = {string1}".format(string1=val))

bigVal = \
    """The sky has given over 
    its bitterness. 
    Out of the dark change 
    all day long 
    rain falls and falls 
    as if it would never end. 
    Still the snow keeps 
    its hold on the ground. 
    But water, water 
    from a thousand runnels! 
    It collects swiftly, 
    dappled with black 
    cuts a way for itself 
    through green ice in the gutters. 
    Drop after drop it falls 
    from the withered grass-stems 
    of the overhanging embankment."""
print(bigVal)
