# create two sets
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

# union
union_set = set1.union(set2)
print("Union:", union_set)

# intersection
intersection_set = set1.intersection(set2)
print("Intersection:", intersection_set)

# difference (set1 - set2)
difference_set = set1.difference(set2)
print("Difference:", difference_set)

# symmetric difference
symmetric_diff = set1.symmetric_difference(set2)
print("Symmetric Difference:", symmetric_diff)
