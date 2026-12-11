my_list = [1, 2, 3, 4, 5]
print("Original List:", my_list)

# Append an element
my_list.append(6)
print("After appending 6:", my_list)

# Insert an element at a specific index
my_list.insert(0, 0)
print("After inserting 0 at index 0:", my_list)

# Remove an element
my_list.remove(3)
print("After removing 3:", my_list)

# Pop an element from the end
popped_element = my_list.pop()
print("Popped element:", popped_element)
print("After popping:", my_list)

# Get the length of the list
print("Length of the list:", len(my_list))