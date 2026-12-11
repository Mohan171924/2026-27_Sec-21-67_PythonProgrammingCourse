students = [
    {"name": "Rengoku", "age": 20, "grade": 85},
    {"name": "Zenitsu", "age": 19, "grade": 90},
    {"name": "Inosuke", "age": 18, "grade": 80}
]

# Sort by grade
sorted_by_grade = sorted(students, key=lambda x: x["grade"], reverse=True)
print("Sorted by Grade:")
for student in sorted_by_grade:
    print(student)

# Sort by age
sorted_by_age = sorted(students, key=lambda x: x["age"])
print("\nSorted by Age:")
for student in sorted_by_age:
    print(student)