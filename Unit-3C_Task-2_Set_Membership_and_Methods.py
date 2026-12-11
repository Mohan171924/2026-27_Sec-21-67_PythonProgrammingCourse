my_set = {1, 2, 3, 4, 5}
print("Original Set:", my_set)

# Check membership
print("Is 3 in the set?", 3 in my_set)
print("Is 6 in the set?", 6 in my_set)

# Set methods
my_set.update([6, 7, 8])
print("After updating:", my_set)

my_set.discard(3)
print("After discarding 3:", my_set)