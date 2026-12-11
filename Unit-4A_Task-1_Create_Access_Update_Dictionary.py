student = {
    "name": "Rengoku",
    "age": 20,
    "grade": 85
}

# Access dictionary values
print(student["name"])  # Output: Rengoku
print(student.get("age"))  # Output: 20

# Update dictionary values
student["age"] = 21
student["grade"] = 90

print(student)  # Output: {'name': 'Rengoku', 'age': 21, 'grade': 90}