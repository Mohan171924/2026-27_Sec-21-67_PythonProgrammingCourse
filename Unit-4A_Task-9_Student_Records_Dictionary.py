student_records = {
    "student1": {
        "name": "Rengoku",
        "age": 20,
        "grade": 85
    },
    "student2": {
        "name": "Zenitsu",
        "age": 19,
        "grade": 90
    }
}
print("Student Records:")
for student_id, student_info in student_records.items():
    print(f"{student_id}: {student_info}")  