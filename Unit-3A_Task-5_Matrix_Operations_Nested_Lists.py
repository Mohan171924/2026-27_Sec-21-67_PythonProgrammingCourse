matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print("Original Matrix:")
for row in matrix:
    print(row)

# Accessing an element
print("Element at position (1, 2):", matrix[1][2])

# Modifying an element
matrix[1][2] = 10
print("Matrix after modifying element at (1, 2):")
for row in matrix:
    print(row)