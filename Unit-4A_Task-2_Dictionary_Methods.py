student = {
    "name": "Rengoku",
    "age": 20,
    "grade": 85
}

# Using keys(), values(), and items() methods
print("Keys:", list(student.keys()))
print("Values:", list(student.values()))
print("Items:", list(student.items()))

# Using get() method with default value
print("Age:", student.get("age", "Not found"))
print("Height:", student.get("height", "Not found"))