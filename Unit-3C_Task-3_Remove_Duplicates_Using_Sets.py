my_list = [1, 2, 2, 3, 4, 4, 5]
print("Original List:", my_list)

# Convert list to set to remove duplicates
unique_set = set(my_list)
print("Set with unique elements:", unique_set)

# Convert back to list if needed
unique_list = list(unique_set)
print("List with unique elements:", unique_list)