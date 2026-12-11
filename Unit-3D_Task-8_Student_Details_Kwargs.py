def print_student_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

# Example usage
print_student_details(name="Alice", age=20, grade="A", major="Computer Science")