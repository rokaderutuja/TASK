numbers = {1, 2, 3, 4, 5}

if 3 in numbers:
    print("3 exists in the set")
else:
    print("3 does not exist in the set")

#Frozen set
# create a frozenset
frozen_numbers = frozenset([1, 2, 3, 4, 5])
print(frozen_numbers)

# try to add an element
frozen_numbers.add(6)
